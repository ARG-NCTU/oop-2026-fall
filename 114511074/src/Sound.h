#pragma once
enum class Cue { Strike, Chime, Treasure, Defeat, Block, Hurt, Finish, Heavy, Count };
void playCue(Cue cue);
void enableAudio(bool enabled);
bool audioCheck();
