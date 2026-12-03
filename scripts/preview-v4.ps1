[CmdletBinding()]
param(
    [string]$HugoPath = 'D:\HugoCache\tools\hugo-0.171.0\hugo.exe',
    [string]$SassDirectory = 'D:\HugoCache\tools\sass-1.108.2\dart-sass',
    [string]$CacheDirectory = 'D:\HugoCache',
    [int]$Port = 1313,
    [switch]$BuildOnly,
    [switch]$IncludeDrafts,
    [string]$Destination = 'D:\HugoCache\migration-v4-build'
)
$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path -Parent $PSScriptRoot
if (-not (Test-Path -LiteralPath $HugoPath -PathType Leaf)) { throw "Hugo not found: $HugoPath" }
if (-not (Test-Path -LiteralPath (Join-Path $SassDirectory 'sass.bat') -PathType Leaf)) { throw "Dart Sass not found: $SassDirectory" }
$hugoVersion = & $HugoPath version
if ($LASTEXITCODE -ne 0 -or $hugoVersion -notmatch 'hugo v0\.171\.0(?:-|\s)') { throw "Expected Hugo 0.171.0; got $hugoVersion" }
$sassVersion = & (Join-Path $SassDirectory 'sass.bat') --version
if ($LASTEXITCODE -ne 0 -or $sassVersion.Trim() -ne '1.108.2') { throw "Expected Dart Sass 1.108.2; got $sassVersion" }
$previousPath = $env:PATH
$previousJsConfig = $env:HUGO_BUILD_NOJSCONFIGINASSETS
try {
    $env:PATH = "$SassDirectory;$previousPath"
    $env:HUGO_BUILD_NOJSCONFIGINASSETS = 'true'
    $common = @('--source', $projectRoot, '--cacheDir', $CacheDirectory, '--noBuildLock')
    if ($IncludeDrafts) { $common += '--buildDrafts' }
    if ($BuildOnly) {
        & $HugoPath @common --environment production --destination $Destination --minify
    } else {
        & $HugoPath server @common --renderToMemory --bind 127.0.0.1 --port $Port --baseURL "http://localhost:$Port/"
    }
    if ($LASTEXITCODE -ne 0) { throw "Hugo exited with code $LASTEXITCODE" }
} finally {
    $env:PATH = $previousPath
    $env:HUGO_BUILD_NOJSCONFIGINASSETS = $previousJsConfig
}
