# -*- coding: utf-8 -*-
"""Stable 36.11 — 11 语言本地化补丁（功能提升正式版）。

EN 为唯一键集合基准；其它语言只覆盖需要翻译的键，未覆盖的自动回退英文，
保证 11 个语言包的键集合严格一致。
"""
import io
import json
import os

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'outputs', 'web', 'locales')

EN = {
    'wn3611_title': 'Stable 36.11 — Feature Promotion',
    'wn_desc3611': 'Verified capabilities from the Dev and Tester channels are promoted to Stable, together with stability and security hardening.',
    'wn_v3611': 'REAL CAPABILITIES · FEATURE HUB · WEATHER 2.0 · BROWSER ULTRA · REPAIR CENTER',
    'wn3611_real': 'Real capabilities',
    'wn3611_real_d': 'Real file access, USB/CD volumes, browser screenshots, Base64 tools and the simulated browser are now part of Stable.',
    'wn3611_hub': 'Feature update hub',
    'wn3611_hub_d': 'A single place for feature status, full build information, release notes and preview switches.',
    'wn3611_weather': 'Weather 2.0 and Date hub',
    'wn3611_weather_d': 'Open-Meteo live weather, a 24-hour timeline, 7-day forecast and Celsius/Fahrenheit switching; month calendar, week numbers, time zones and local events.',
    'wn3611_copilot': 'Copilot Extreme',
    'wn3611_copilot_d': 'Persistent sessions, suggested prompts, local intent routing and real actions such as opening apps, switching themes and looking up weather and dates.',
    'wn3611_install': 'Install 2.0 and Browser Ultra',
    'wn3611_install_d': 'Package catalog, pausable install queue, disk usage and uninstall; tab groups, history and bookmarks, split view, find in page and a privacy shield.',
    'wn3611_security': 'Stability and security',
    'wn3611_security_d': 'A safe arithmetic evaluator replaces eval, external links are hardened, URLs are normalised, local data self-heals and a Repair Center offers six live security checks.',
    'wn3611_note': 'Notes',
    'wn3611_note_d': 'This release promotes features already verified in the Dev and Tester channels. Live weather needs a network connection; offline it shows clearly labelled simulated data. Local data stays in this browser.',
    'welcome_body_3611': 'Setup is complete. Windows Simulator Stable 36.11 — verified features promoted from Dev and Tester.',
    'version_v3611': '36.11 Stable',
}

ZH = {
    'wn3611_title': 'Stable 36.11 正式版更新',
    'wn_desc3611': '将 Dev 与 Tester 通道经过验证的能力正式转入 Stable 通道，并带来稳定性与安全加固。',
    'wn_v3611': '真实能力 · 功能中心 · 天气 2.0 · 浏览器 Ultra · 修复中心',
    'wn3611_real': '真实能力提升',
    'wn3611_real_d': '真实文件访问、USB/CD 卷、浏览器截屏、Base64 工具与模拟浏览器正式进入 Stable。',
    'wn3611_hub': '功能更新中心',
    'wn3611_hub_d': '集中展示功能状态、完整版本信息、推送说明与预览开关。',
    'wn3611_weather': '天气 2.0 与日期中心',
    'wn3611_weather_d': 'Open-Meteo 实时天气、24 小时时间轴、7 天预报与摄氏/华氏切换；月历、周数、时区与本机事件。',
    'wn3611_copilot': 'Copilot 大扩展',
    'wn3611_copilot_d': '多会话、建议提示、本地意图路由与打开应用、切换主题、查询天气日期等真实动作。',
    'wn3611_install': '安装模拟 2.0 与浏览器 Ultra',
    'wn3611_install_d': '软件包目录、可暂停安装队列、磁盘占用与卸载；标签分组、历史收藏、分屏、页内查找与隐私护盾。',
    'wn3611_security': '稳定性与安全更新',
    'wn3611_security_d': '安全算术求值器替代 eval、外链协议加固、URL 规范化、本地数据自愈与六项实时安全检查的修复中心。',
    'wn3611_note': '说明',
    'wn3611_note_d': '本版本整合 Dev 与 Tester 通道的已验证功能；实时天气需联网，离线时显示明确标注的模拟数据。本地数据仅保存在当前浏览器中。',
    'welcome_body_3611': '安装已完成。Windows Simulator Stable 36.11，Dev 与 Tester 已验证功能正式转入。',
    'version_v3611': '36.11 Stable',
}

LOCAL = {
    'zh-TW': {
        'wn3611_title': 'Stable 36.11 正式版更新',
        'wn3611_real': '真實能力提升',
        'wn3611_hub': '功能更新中心',
        'wn3611_weather': '天氣 2.0 與日期中心',
        'wn3611_security': '穩定性與安全更新',
        'welcome_body_3611': '安裝已完成。Windows Simulator Stable 36.11。',
    },
    'zh-HK': {
        'wn3611_title': 'Stable 36.11 正式版更新',
        'wn3611_real': '真實能力提升',
        'wn3611_hub': '功能更新中心',
        'wn3611_weather': '天氣 2.0 與日期中心',
        'wn3611_security': '穩定性與安全更新',
        'welcome_body_3611': '安裝已完成。Windows Simulator Stable 36.11。',
    },
    'ja-JP': {
        'wn3611_title': 'Stable 36.11 機能統合リリース',
        'wn3611_real': '実機能の強化',
        'wn3611_hub': '機能更新センター',
        'wn3611_weather': '天気 2.0 と日付センター',
        'wn3611_security': '安定性とセキュリティ',
        'welcome_body_3611': 'セットアップが完了しました。Windows Simulator Stable 36.11。',
    },
    'ko-KR': {
        'wn3611_title': 'Stable 36.11 기능 통합 릴리스',
        'wn3611_real': '실제 기능 강화',
        'wn3611_hub': '기능 업데이트 센터',
        'wn3611_weather': '날씨 2.0 및 날짜 센터',
        'wn3611_security': '안정성 및 보안',
        'welcome_body_3611': '설치가 완료되었습니다. Windows Simulator Stable 36.11.',
    },
    'de-DE': {
        'wn3611_real': 'Reale Funktionen',
        'wn3611_hub': 'Funktions-Update-Hub',
        'wn3611_weather': 'Wetter 2.0 und Datum',
        'wn3611_security': 'Stabilität und Sicherheit',
    },
    'fr-FR': {
        'wn3611_real': 'Fonctions réelles',
        'wn3611_hub': 'Centre de mise à jour',
        'wn3611_weather': 'Météo 2.0 et date',
        'wn3611_security': 'Stabilité et sécurité',
    },
    'es-ES': {
        'wn3611_real': 'Funciones reales',
        'wn3611_hub': 'Centro de actualizaciones',
        'wn3611_weather': 'Tiempo 2.0 y fecha',
        'wn3611_security': 'Estabilidad y seguridad',
    },
    'pt-BR': {
        'wn3611_real': 'Recursos reais',
        'wn3611_hub': 'Central de atualizações',
        'wn3611_weather': 'Clima 2.0 e data',
        'wn3611_security': 'Estabilidade e segurança',
    },
}

KEY_LIST = sorted(EN.keys())
KEYS = {}
for code in ['en-US', 'zh-CN', 'zh-TW', 'en-GB', 'ja-JP', 'ko-KR', 'fr-FR', 'de-DE', 'es-ES', 'pt-BR', 'zh-HK']:
    if code == 'zh-CN':
        base = dict(ZH)
    elif code in ('zh-HK', 'zh-TW'):
        base = dict(ZH)
    else:
        base = dict(EN)
    base.update(LOCAL.get(code, {}))
    KEYS[code] = base

assert all(set(v.keys()) == set(KEY_LIST) for v in KEYS.values()), '3611 语言包键集合不一致'
assert len(KEY_LIST) == 19, '3611 键数量异常: %d' % len(KEY_LIST)


def apply():
    for code, data in KEYS.items():
        p = os.path.join(BASE, code + '.json')
        if not os.path.isfile(p):
            continue
        with io.open(p, 'r', encoding='utf-8') as f:
            cur = json.load(f)
        cur.update(data)
        with io.open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(cur, ensure_ascii=False, indent=2))
        print(code, len(cur))


if __name__ == '__main__':
    apply()
