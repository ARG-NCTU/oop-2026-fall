#include "Sound.h"
#include <SFML/Audio.hpp>
#include <algorithm>
#include <array>
#include <cmath>
#include <vector>

namespace {
constexpr int rate=22050;
using Samples=std::vector<sf::Int16>;
constexpr double tau=6.28318530718;

// Short, softly gated notes. A second harmonic makes the bells shimmer.
void note(Samples& track,double start,double duration,double midi,double volume,double bend=0) {
    int first=int(rate*start), length=int(rate*duration);
    double hz=440*std::pow(2.,(midi-69)/12.);
    for (int i=0;i<length && first+i<int(track.size());++i) {
        double t=double(i)/rate, u=double(i)/length;
        double phase=tau*hz*t*(1+bend*u/2);
        double envelope=std::min(1.,t*150)*(1-u)*(1-u);
        double wave=std::sin(phase)+0.24*std::sin(phase*2)+0.13*std::sin(phase*3);
        auto& sample=track[first+i];
        sample=sf::Int16(std::clamp(sample+volume*envelope*wave,-32000.,32000.));
    }
}

Samples theme() {
    // 16 bars in A minor, 112.5 BPM. Bass, plucked arpeggio and an answering melody.
    constexpr double step=4./15;
    Samples song(int(128*step*rate));
    const int roots[]={45,41,48,43,45,41,38,40,41,43,40,45,38,43,40,45};
    const int lead[][8]={
        {76,0,81,83,84,0,83,81},{79,0,76,0,72,76,77,0},
        {76,79,84,0,86,84,79,0},{83,0,81,79,74,0,0,0},
        {72,76,81,0,84,83,81,76},{77,0,81,84,88,0,84,81},
        {86,84,81,0,77,81,74,0},{76,80,83,0,88,0,0,0},
        {89,0,88,84,81,0,84,0},{86,0,83,79,74,79,83,0},
        {88,86,83,0,79,76,79,0},{81,0,84,88,91,0,88,84},
        {86,0,89,88,86,81,77,0},{79,83,86,0,88,86,83,0},
        {80,83,88,0,86,83,80,0},{81,0,76,72,69,0,0,0}
    };
    for (int bar=0;bar<16;++bar) {
        int root=roots[bar], third=(root==45 || root==38 || bar==10)?3:4;
        int arp[]={0,7,12,third,7,12,third,7};
        for (int i=0;i<8;++i) {
            double t=(bar*8+i)*step;
            if (i%4==0) note(song,t,0.93,root,5500);
            note(song,t,0.42,root+12+arp[i],2100);
            if (lead[bar][i]) note(song,t,0.58,lead[bar][i],4200);
            if (i%2==0) note(song,t,0.09,46,1900,-0.8);
        }
    }
    return song;
}

Samples effect(Cue cue) {
    Samples s(rate*3/4);
    switch (cue) {
        case Cue::Strike:
            note(s,0,.15,89,9000,-.88);
            note(s,.085,.17,53,15000,-.67);
            note(s,.09,.12,96,4500); break;
        case Cue::Block:
            note(s,0,.35,85,9500);
            note(s,.025,.32,92,6800);
            note(s,.06,.28,97,4100); break;
        case Cue::Chime: case Cue::Treasure: case Cue::Finish:
            for (int i=0;i<4;++i)
                note(s,.083*i,.34,(cue==Cue::Chime?72:cue==Cue::Finish?79:84)+i*3,7600);
            break;
        case Cue::Hurt: case Cue::Heavy:
            note(s,.18,.29,cue==Cue::Heavy?44:51,13500,-.79);
            note(s,.21,.14,65,5500,-.72); break;
        case Cue::Defeat:
            for (int i=0;i<4;++i) note(s,.13*i,.33,72-4*i,9000);
            break;
        default: break;
    }
    return s;
}

struct Mixer {
    static constexpr int count=int(Cue::Count);
    sf::SoundBuffer score;
    std::array<sf::SoundBuffer,count> clips;
    sf::Sound music;
    std::array<sf::Sound,8> voices;
    unsigned next=0;
    Mixer() {
        auto song=theme();
        score.loadFromSamples(song.data(),song.size(),1,rate);
        music.setBuffer(score);
        music.setLoop(true);
        music.setVolume(30);
        for (int i=0;i<count;++i) {
            auto s=effect(Cue(i));
            clips[i].loadFromSamples(s.data(),s.size(),1,rate);
        }
    }
};
Mixer& mixer() {
    static Mixer value;
    return value;
}
}
void enableAudio(bool enabled) {
    auto& m=mixer();
    if (enabled) m.music.play();
    else {
        m.music.pause();
        for (auto& v:m.voices) v.stop();
    }
}
void playCue(Cue cue) {
    auto& m=mixer();
    auto& v=m.voices[m.next++%m.voices.size()];
    v.stop();
    v.setBuffer(m.clips[int(cue)]);
    v.setVolume(55);
    v.play();
}
bool audioCheck() {
    auto& m=mixer();
    if (m.score.getDuration().asSeconds()<34 || !m.music.getLoop()) return false;
    for (auto& b:m.clips)
        if (!b.getSampleCount() || *std::max_element(b.getSamples(),b.getSamples()+b.getSampleCount())<1000)
            return false;
    return true;
}
