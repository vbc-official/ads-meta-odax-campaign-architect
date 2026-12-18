<#
.SYNOPSIS
PowerShell runner for standalone skill repository ads-meta-odax-campaign-architect.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ads-meta-odax-campaign-architect'
)

$ErrorActionPreference = 'Stop'
$SkillId = '126'
$SkillSlug = 'ads-meta-odax-campaign-architect'
$RepoUrl = 'https://github.com/vbc-official/ads-meta-odax-campaign-architect.git'

$RequiredInputs = @(
    @{ Field = 'Mục tiêu kinh doanh & Funnel'; Detail = 'Bán hàng trực tiếp trên Web/Shop, thu Lead điền form, hay chốt đơn qua tin nhắn Messenger.' },
    @{ Field = 'Ngân sách ngày & Giá trị AOV/CPA mục tiêu'; Detail = 'Tổng ngân sách dự kiến mỗi ngày (VND), giá trị đơn hàng trung bình (AOV) và CPA/ROAS hòa vốn.' },
    @{ Field = 'Tài sản quảng cáo & Pixel/CAPI'; Detail = 'ID Pixel/Dataset, sự kiện chuyển đổi chính (Purchase, Lead, CompleteRegistration) và số lượng creative sẵn có.' },
    @{ Field = 'Dữ liệu lịch sử tài khoản'; Detail = 'Lượng chuyển đổi trung bình 7 ngày gần nhất, tệp đối tượng Broad/Lookalike/Custom Audience hiện có.' }
)
$Checklist = @(
    'Sơ đồ cấu trúc chiến dịch Meta Ads ODAX v24.0 (Campaign - Ad Set - Ad) kèm bảng phân bổ ngân sách ABO/CBO.',
    'Bảng tính ngân sách tối thiểu thoát Learning Phase theo CPA mục tiêu của từng dòng sản phẩm.',
    'Bộ quy tắc đặt tên (Naming Convention) và Automated Rules bảo vệ ngân sách.',
    'Checklist kiểm tra trước khi Publish (Pixel/CAPI, Attribution Window 7-day click 1-day view, UTM).'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Thiết lập cấu trúc Meta Ads ODAX v24.0 (ABO và CBO)'
            Category = 'Quảng cáo Trả phí Đa kênh (Paid Ads & Growth)'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
