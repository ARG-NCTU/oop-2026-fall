param([switch]$Test,[switch]$Preview,[switch]$Replay)
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
$env:Path = "$(Resolve-Path ../mingw64/bin);$env:Path"
$sf = '../SFML-2.6.2'
$outDir = if ($Preview) { "build/preview" } else { "build" }
New-Item -Force -ItemType Directory $outDir | Out-Null
foreach ($lib in 'graphics','window','system','audio') {
    Copy-Item "$sf/bin/sfml-$lib-2.dll" $outDir
}
Copy-Item "$sf/bin/openal32.dll" $outDir
foreach ($dll in 'libgcc_s_seh-1','libstdc++-6','libwinpthread-1') {
    Copy-Item "../mingw64/bin/$dll.dll" $outDir
}
$flags = @('-std=c++17','-Wall','-Wextra','-O1','-Isrc',"-I$sf/include")
$paths = @('-L../mingw64/lib','-B../mingw64/lib/gcc/x86_64-w64-mingw32/13.1.0/','-B../mingw64/x86_64-w64-mingw32/lib/')
$libs = @("-L$sf/lib",'-lsfml-graphics','-lsfml-window','-lsfml-system','-lsfml-audio','-limm32')
$objects = @()
foreach ($file in Get-ChildItem src/*.cpp) {
    $obj = "$outDir/$($file.BaseName).o"
    $inputs = @($file) + @(Get-ChildItem src/*.h)
    if (!(Test-Path $obj) -or ($inputs | Where-Object LastWriteTime -gt (Get-Item $obj).LastWriteTime)) {
        g++ @paths @flags -c "src/$($file.Name)" -o $obj
        if ($LASTEXITCODE) { throw "Compile failed in $file" }
    }
    if ($file.BaseName -ne 'main') { $objects += $obj }
}
g++ @paths "$outDir/main.o" @objects @libs -mwindows -o "$outDir/DungeonQuest.exe"
if ($LASTEXITCODE) { throw 'Link failed' }
if ($Test -or $Replay) {
    g++ @paths @flags tests/test.cpp @objects @libs -o "$outDir/tests.exe"
    if ($LASTEXITCODE) { throw 'Test build failed' }
    & "./$outDir/tests.exe"
    if ($LASTEXITCODE) { throw 'Tests failed' }
    Write-Host 'Tests passed'
}
if ($Replay) {
    # tests.exe writes both input streams under build, including preview builds.
    $runDir = New-Item -ItemType Directory -Force "$outDir/replays/$([guid]::NewGuid().ToString('N'))"
    Copy-Item build/win.txt,build/loss.txt -Destination $runDir.FullName
    foreach ($mode in '--audio-check','--replay') {
        $process = Start-Process -FilePath (Resolve-Path "$outDir/DungeonQuest.exe").Path -ArgumentList $mode -WorkingDirectory $runDir.FullName -WindowStyle Hidden -Wait -PassThru
        if ($process.ExitCode -ne 0) { throw "$mode failed with exit code $($process.ExitCode)" }
    }
    foreach ($frame in 'title','help','play','bag','strike','timeout','claw','floor6','boss','win','loss','retry') {
        $image = Get-Item (Join-Path $runDir.FullName "$frame.png")
        if (!$image.Length) { throw "Empty screenshot $frame.png" }
    }
    Write-Host "Audio check and replay passed. Screenshots in $($runDir.FullName)"
}
