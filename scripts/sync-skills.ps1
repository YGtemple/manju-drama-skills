# 双端同步：本地技能目录 <-> GitHub 仓库
#
# 本地： %LOCALAPPDATA%\Doubao\User Data\Profile 1\.doubao\agent_mode\workspace\.user_skills
# 仓库： <repo>\skills
#
# 默认方向 仓库 -> 本地（以公开仓库为准，用于换机、补齐、被清理后的恢复）
# 改动技能后用 -FromLocal 反向，加 -Push 直接提交并推送。
#
# 用法：
#   .\scripts\sync-skills.ps1                      # 全部，仓库 -> 本地
#   .\scripts\sync-skills.ps1 -Skill shot-language-director
#   .\scripts\sync-skills.ps1 -Skill short-story-hitlab -FromLocal -Push
#   .\scripts\sync-skills.ps1 -Check               # 只比对，不写入

param(
    [string]$Skill = "",
    [switch]$FromLocal,
    [switch]$Push,
    [switch]$Check,
    [string]$LocalRoot = (Join-Path $env:LOCALAPPDATA "Doubao\User Data\Profile 1\.doubao\agent_mode\workspace\.user_skills")
)

$ErrorActionPreference = "Stop"

$RepoRoot   = Split-Path -Parent $PSScriptRoot
$RepoSKills = Join-Path $RepoRoot "skills"

if (-not (Test-Path -LiteralPath $LocalRoot)) { throw "本地技能目录不存在: $LocalRoot" }
if (-not (Test-Path -LiteralPath $RepoSKills)) { throw "仓库 skills 目录不存在: $RepoSKills" }

function Get-FileMap([string]$root) {
    $map = @{}
    if (-not (Test-Path -LiteralPath $root)) { return $map }
    Get-ChildItem -LiteralPath $root -Recurse -File -Force |
        Where-Object { $_.FullName -notmatch '\\\.git\\' } |
        ForEach-Object {
            $rel = $_.FullName.Substring($root.Length + 1)
            try {
                # 行尾统一去掉 \r 再算哈希：Windows 检出为 CRLF、技能写入为 LF，
                # 内容相同的文件不应报差异。
                $text = [System.IO.File]::ReadAllText($_.FullName) -replace "`r", ""
                $bytes = [System.Text.Encoding]::UTF8.GetBytes($text)
                $hash = [System.Security.Cryptography.MD5]::Create()
                $map[$rel] = [System.BitConverter]::ToString($hash.ComputeHash($bytes))
            } catch {
                $map[$rel] = "BIN:" + $_.Length
            }
        }
    return $map
}

function Compare-Skill([string]$a, [string]$b, [string]$label) {
    $ma = Get-FileMap $a
    $mb = Get-FileMap $b
    $onlyA = @($ma.Keys | Where-Object { -not $mb.ContainsKey($_) })
    $onlyB = @($mb.Keys | Where-Object { -not $ma.ContainsKey($_) })
    $diff  = @($ma.Keys | Where-Object { $mb.ContainsKey($_) -and $mb[$_] -ne $ma[$_] })
    $total = $onlyA.Count + $onlyB.Count + $diff.Count
    if ($total -eq 0) { Write-Host ("  OK   " + $label); return 0 }
    Write-Host ("  DIFF " + $label + "  (仅左 " + $onlyA.Count + " / 仅右 " + $onlyB.Count + " / 长度不同 " + $diff.Count + ")")
    $onlyA | Select-Object -First 5 | ForEach-Object { Write-Host ("       左独有 " + $_) }
    $onlyB | Select-Object -First 5 | ForEach-Object { Write-Host ("       右独有 " + $_) }
    $diff  | Select-Object -First 5 | ForEach-Object { Write-Host ("       长度不同 " + $_) }
    return $total
}

$names = if ($Skill) { @($Skill) } else { (Get-ChildItem -LiteralPath $RepoSKills -Directory).Name }

if ($Check) {
    Write-Output "比对：左=本地  右=仓库"
    $bad = 0
    foreach ($n in $names) {
        $bad += Compare-Skill (Join-Path $LocalRoot $n) (Join-Path $RepoSKills $n) $n
    }
    if ($bad -eq 0) { Write-Output "全部一致。" } else { Write-Output ("不一致项共 " + $bad + " 处。") }
    return
}

foreach ($n in $names) {
    $src = if ($FromLocal) { Join-Path $LocalRoot $n } else { Join-Path $RepoSKills $n }
    $dst = if ($FromLocal) { Join-Path $RepoSKills $n } else { Join-Path $LocalRoot $n }
    if (-not (Test-Path -LiteralPath $src)) { Write-Output ("跳过（源不存在）" + $n); continue }
    if (Test-Path -LiteralPath $dst) { Remove-Item -LiteralPath $dst -Recurse -Force }
    Copy-Item -LiteralPath $src -Destination $dst -Recurse -Force
    $dir = if ($FromLocal) { "本地 -> 仓库" } else { "仓库 -> 本地" }
    Write-Output ("同步 " + $n + "   " + $dir)
}

if ($FromLocal) {
    git -C $RepoRoot add -A
    $staged = git -C $RepoRoot diff --cached --name-only
    if (-not $staged) {
        Write-Output "仓库无变化，不提交。"
    } else {
        git -C $RepoRoot commit -m ("sync skills: " + ($names -join ", "))
        if ($Push) {
            git -C $RepoRoot push
            Write-Output "已推送。"
        } else {
            Write-Output "已提交，未推送（加 -Push 推送）。"
        }
    }
}

Write-Output ""
Write-Output "校验："
foreach ($n in $names) { Compare-Skill (Join-Path $LocalRoot $n) (Join-Path $RepoSKills $n) $n | Out-Host }
