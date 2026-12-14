param([string]$Destination = "build/hero-plus")
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
& ./build.ps1 -Test -Preview
$dest = $Destination
New-Item -ItemType Directory -Force $dest | Out-Null
$files = @('libgcc_s_seh-1.dll','libstdc++-6.dll','libwinpthread-1.dll',
           'openal32.dll','sfml-audio-2.dll','sfml-graphics-2.dll','sfml-system-2.dll','sfml-window-2.dll')
foreach ($file in $files) { Copy-Item "build/preview/$file" $dest }
Copy-Item build/preview/DungeonQuest.exe "$dest/勇者是隻貓.exe"
Copy-Item README.md,DESIGN.md,PROJECT_PLAN.md $dest
Copy-Item ../SFML-2.6.2/license.md "$dest/SFML-license.md"
$paths = ($files + @('勇者是隻貓.exe','README.md','DESIGN.md','PROJECT_PLAN.md','SFML-license.md')) | ForEach-Object { "$dest/$_" }
New-Item -ItemType Directory -Force "$dest/docs/playtests" | Out-Null
Copy-Item docs/playtests/*.md,docs/playtests/*.png "$dest/docs/playtests"
$paths += "$dest/docs"
Compress-Archive -LiteralPath $paths -DestinationPath 勇者是隻貓-Windows-x64.zip -Force
