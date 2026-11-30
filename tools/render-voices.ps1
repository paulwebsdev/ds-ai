param([Parameter(Mandatory=$true)][string]$InputJson,[Parameter(Mandatory=$false)][string]$OutputFolder = ".\voice-output")
$ErrorActionPreference="Stop"
Add-Type -AssemblyName System.Speech
$job=Get-Content -LiteralPath $InputJson -Raw -Encoding UTF8 | ConvertFrom-Json
if($job.format -ne "paulvoice" -or $job.format_version -ne 1){throw "Unsupported PAUL AI voice job format."}
if(-not $job.clips -or $job.clips.Count -eq 0){throw "The job contains no voice clips."}
New-Item -ItemType Directory -Force -Path $OutputFolder | Out-Null
$synth=New-Object System.Speech.Synthesis.SpeechSynthesizer
try{foreach($clip in $job.clips){
 if([string]::IsNullOrWhiteSpace([string]$clip.text)){throw "A clip has empty dialogue text."}
 $synth.Rate=[Math]::Max(-10,[Math]::Min(10,[int]$clip.rate));$synth.Volume=[Math]::Max(0,[Math]::Min(100,[int]$clip.volume))
 if(-not [string]::IsNullOrWhiteSpace([string]$clip.voice_name)){try{$synth.SelectVoice([string]$clip.voice_name)}catch{Write-Warning "Requested voice unavailable; using system default."}}
 $name=[IO.Path]::GetFileName([string]$clip.output_filename)
 if([string]::IsNullOrWhiteSpace($name) -or [IO.Path]::GetExtension($name) -ne ".wav"){throw "Invalid WAV output filename."}
 $target=Join-Path $OutputFolder $name;$synth.SetOutputToWaveFile($target);$synth.Speak([string]$clip.text);$synth.SetOutputToNull();Write-Host "Created $target"
}}finally{$synth.Dispose()}
Write-Host "Finished. WAV files are in: $((Resolve-Path $OutputFolder).Path)"
