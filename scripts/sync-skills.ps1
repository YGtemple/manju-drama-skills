# 三端同步：两个本地技能目录 <-> GitHub 仓库
#
# 仓库： <repo>\skills                         <- 唯一版本源
# 本地A： %USERPROFILE%\Doubao\skills            <- 客户端常用、你能直接看到的那份
# 本地B： %LOCALAPPDATA%\Doubao\User Data\Profile 1\.doubao\agent_mode\workspace\.user_skills
#                                               <- agent 工作目录里的那份
#
# 默认方向 仓库 -> 两个本地（换机、补齐、被清空后的恢复）
# 改完技能后用 -FromLocal -Push：以本地A为源推到仓库，再回灌本地B。
#
# 用法：
#   .\scripts\sync-skills.ps1                              # 全部：仓库 -> 两个本地
#   .\scripts\sync-skills.ps1 -Skill shot-language-director
#   .\scripts\sync-skills.ps1 -Skill short-story-hitlab -FromLocal -Push
#   .\scripts\sync-skills.ps1 -Check                       # 只体检，不写入

param(
    [string]$Skill = "",
    [switch]$FromLocal,
    [switch]$Push,
    [switch]$Check,
    [string[]]$LocalRoots = @()
)

$ErrorActionPreference = "Stop"

$RepoRoot   = Split-Path -Parent $PSScriptRoot
$RepoSKills = Join-Path $RepoRoot "skills"

if ($LocalRoots.Count -eq 0) {
    $LocalRoots = @(
        (Join-Path $env:USERPROFILE "Doubao\skills"),
        (Join-Path $env:LOCALAPPDATA "Doubao\User Data\Profile 1\.doubao\agent_mode\workspace\.user_skills")
    )
}
$LocalRoots = @($LocalRoots | Where-Object { $_ -and (Test-Path -LiteralPath $_) })

if (-not (Test-Path -LiteralPath $RepoSKills)) { throw "仓库 skills 目录不存在: $RepoSKills" }
if ($LocalRoots.Count -eq 0) { throw "两个本地技能目录都不存在，无法同步。" }

function Get-FileMap([string]$root) {
    $map = @{}
    if (-not (Test-Path -LiteralPath $root)) { return $map }
    Get-ChildItem -LiteralPath $root -Recurse -File -Force |
        Where-Object { $_.FullName -notmatch '\\\.git\\' } |
        ForEach-Object {
            $rel = $_.FullName.Substring($root.Length + 1)
            try {
                # 去掉行尾 \r 再算 MD5：Windows 检出是 CRLF、技能写入是 LF，
                # 内容相同的文件不该报差异。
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
    Write-Host ("  DIFF " + $label + "  (仅左 " + $onlyA.Count + " / 仅右 " + $onlyB.Count + " / 内容不同 " + $diff.Count + ")")
    $onlyA | Select-Object -First 5 | ForEach-Object { Write-Host ("       左独有 " + $_) }
    $onlyB | Select-Object -First 5 | ForEach-Object { Write-Host ("       右独有 " + $_) }
    $diff  | Select-Object -First 5 | ForEach-Object { Write-Host ("       内容不同 " + $_) }
    return $total
}

$names = if ($Skill) { @($Skill) } else { (Get-ChildItem -LiteralPath $RepoSKills -Directory).Name }

function Tag([string]$root) {
    if ($root -like "*\Doubao\skills") { return "本地A " } else { return "本地B " }
}

if ($Check) {
    $bad = 0
    foreach ($n in $names) {
        foreach ($root in $LocalRoots) {
            $bad += Compare-Skill (Join-Path $root $n) (Join-Path $RepoSKills $n) ((Tag $root) + $n)
        }
    }
    if ($bad -eq 0) { Write-Output "三端一致。" } else { Write-Output ("不一致共 " + $bad + " 处。") }
    return
}

if ($FromLocal) {
    $srcRoot = $LocalRoots[0]
    Write-Output ("源 = " + $srcRoot)
    foreach ($n in $names) {
        $src = Join-Path $srcRoot $n
        $dst = Join-Path $RepoSKills $n
        if (-not (Test-Path -LiteralPath $src)) { Write-Output ("跳过（本地没有）" + $n); continue }
        if (Test-Path -LiteralPath $dst) { Remove-Item -LiteralPath $dst -Recurse -Force }
        Copy-Item -LiteralPath $src -Destination $dst -Recurse -Force
        Write-Output ("  本地 -> 仓库   " + $n)
    }
    git -C $RepoRoot add -A
    $staged = git -C $RepoRoot diff --cached --name-only
    if (-not $staged) {
        Write-Output "仓库无变化，不提交。"
    } else {
        git -C $RepoRoot commit -m ("sync skills: " + ($names -join ", ")) | Out-Null
        if ($Push) { git -C $RepoRoot push | Out-Null; Write-Output "已提交并推送。" }
        else { Write-Output "已提交，未推送（加 -Push）。" }
    }
}

foreach ($root in $LocalRoots) {
    foreach ($n in $names) {
        $src = Join-Path $RepoSKills $n
        $dst = Join-Path $root $n
        if (-not (Test-Path -LiteralPath $src)) { continue }
        if (Test-Path -LiteralPath $dst) { Remove-Item -LiteralPath $dst -Recurse -Force }
        Copy-Item -LiteralPath $src -Destination $dst -Recurse -Force
    }
    Write-Output ("仓库 -> " + $root + "  完成")
}

Write-Output ""
Write-Output "校验："
foreach ($n in $names) {
    foreach ($root in $LocalRoots) {
        [void](Compare-Skill (Join-Path $root $n) (Join-Path $RepoSKills $n) ((Tag $root) + $n))
    }
}
