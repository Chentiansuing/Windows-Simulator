# -*- coding: utf-8 -*-
"""Stable 38.0 — locale patch for the 5032..9263 promotion (11 languages)."""
import io
import json
import os

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'outputs', 'web', 'locales')

EN = {
    'version_v38': '38.0 Stable',
    'welcome_body_38': 'Setup complete. Windows Simulator Stable 38.0 promotes fourteen more Tester-validated builds.',
    'wn38_title': 'Stable 38.0 — the full toolchain',
    'wn38_desc': 'Fourteen verified Tester builds promoted, with the unstable-build faults removed and every tool behaving normally.',
    'wn38_promoted': 'Promoted builds',
    'wn38_promoted_d': '5032, 6012n, 7001, 8001, 8130, 8709, 9876, 0564, 2901, 5013, 9513, 0283, 8832 and 9263 — all validated in the Tester channel.',
    'wn38_tools': 'Everyday tools',
    'wn38_tools_d': 'Photo Viewer, Archive Tool and Disk Cleaner join Stable; every action completes normally with a clear result.',
    'wn38_power': 'Power tools',
    'wn38_power_d': 'AI butler 2.0, File Explorer Pro, multi-user lock and Widget Studio join the stable feature set.',
    'wn38_account': 'Accounts & devices',
    'wn38_account_d': 'Local accounts, AI mail fill, smart pen, phone link, capture and AI vision are all carried forward.',
    'wn38_stable': 'Stabilised',
    'wn38_stable_d': "Tester 9263's deliberate simulated faults are disabled in Stable — no injected hangs, crashes, missing files, artifacts or tearing.",
}
ZH = {
    'version_v38': '38.0 Stable',
    'welcome_body_38': '安装已完成。Windows Simulator Stable 38.0 又晋升了十四个经过 Tester 验证的版本。',
    'wn38_title': 'Stable 38.0 — 完整工具链',
    'wn38_desc': '十四个验证版本晋升，不稳定版的故意故障已移除，所有工具行为恢复正常。',
    'wn38_promoted': '晋升版本',
    'wn38_promoted_d': '5032、6012n、7001、8001、8130、8709、9876、0564、2901、5013、9513、0283、8832、9263——全部经过 Tester 通道验证。',
    'wn38_tools': '日常工具',
    'wn38_tools_d': '照片查看器、归档工具与磁盘清理正式进入 Stable，所有操作均正常完成并给出明确结果。',
    'wn38_power': '效率套件',
    'wn38_power_d': 'AI 管家 2.0、文件资源管理器 Pro、多用户与锁屏、小组件工坊加入稳定功能集。',
    'wn38_account': '账号与设备',
    'wn38_account_d': '本地账号中心、AI 邮箱填写、智能笔、手机连接、截图与 AI 视觉全部保留。',
    'wn38_stable': '稳定化',
    'wn38_stable_d': 'Tester 9263 故意注入的模拟故障在 Stable 中已禁用——不再出现卡死、崩溃、文件缺失、花屏或撕裂。',
}
assert set(EN) == set(ZH)

LANGS = ['zh-CN', 'zh-TW', 'en-US', 'ja-JP', 'ko-KR', 'en-GB', 'fr-FR', 'de-DE', 'es-ES', 'pt-BR', 'zh-HK']
ZH_LOCALES = ('zh-CN', 'zh-TW', 'zh-HK')
for code in LANGS:
    p = os.path.join(BASE, code + '.json')
    if not os.path.isfile(p):
        continue
    with io.open(p, 'r', encoding='utf-8') as f:
        cur = json.load(f)
    cur.update(ZH if code in ZH_LOCALES else EN)
    with io.open(p, 'w', encoding='utf-8') as f:
        f.write(json.dumps(cur, ensure_ascii=False, indent=2))
    print(code, len(cur))
