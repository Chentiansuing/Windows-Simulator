# -*- coding: utf-8 -*-
"""Stable 37.0 — locale patch for the promoted Tester feature set (11 languages)."""
import io
import json
import os

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'outputs', 'web', 'locales')

EN = {
    'version_v37': '37.0 Stable',
    'welcome_body_37': 'Setup complete. Windows Simulator Stable 37.0 promotes the Tester-validated features.',
    'wn37_title': 'Stable 37.0 — Tester promotion',
    'wn37_desc': 'Nine verified Tester builds promoted to Stable, plus offline i18n and the localhost bridge toolchain.',
    'wn37_promoted': 'Promoted builds',
    'wn37_promoted_d': '6051, 6438, 7130, 9001, 0123, 26312, 26330, 2139a and 3265 — all validated in the Tester channel.',
    'wn37_stability': 'Stability & security',
    'wn37_stability_d': 'Embedded 11-language dictionary prevents raw i18n keys under file://; bridge host/command allowlists and local-only runtime stay enforced.',
    'wn37_bridge': 'Localhost bridge',
    'wn37_bridge_d': 'Real whitelisted HTTP relay, local command runner, filesystem search, retry/failover and latency probes.',
    'wn37_hub': 'Super Hub',
    'wn37_hub_d': 'Bridge Lab, Run Queue, Search Lab, AI Companion 4, Privacy Shield, Sync Center and Game Vault in one place.',
}
ZH = {
    'version_v37': '37.0 Stable',
    'welcome_body_37': '安装已完成。Windows Simulator Stable 37.0 已将 Tester 验证特性晋升为正式版。',
    'wn37_title': 'Stable 37.0 — Tester 特性晋升',
    'wn37_desc': '九个已在 Tester 验证的版本晋升到 Stable，并带来离线本地化与本机桥接工具链。',
    'wn37_promoted': '晋升版本',
    'wn37_promoted_d': '6051、6438、7130、9001、0123、26312、26330、2139a、3265——全部经过 Tester 通道验证。',
    'wn37_stability': '稳定性与安全',
    'wn37_stability_d': '内嵌 11 语言字典让 file:// 打开也不再裸露本地化键；桥接主机/命令白名单与纯本机运行继续强制生效。',
    'wn37_bridge': '本机桥接',
    'wn37_bridge_d': '真实白名单 HTTP 中继、本地命令运行、磁盘搜索，以及重试、故障转移与延迟探测。',
    'wn37_hub': '超级中心',
    'wn37_hub_d': '桥接实验室、运行队列、搜索实验室、AI 管家 4、隐私护盾、同步中心与游戏金库集中在一页。',
}
assert set(EN) == set(ZH)

LANGS = ['zh-CN','zh-TW','en-US','ja-JP','ko-KR','en-GB','fr-FR','de-DE','es-ES','pt-BR','zh-HK']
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
