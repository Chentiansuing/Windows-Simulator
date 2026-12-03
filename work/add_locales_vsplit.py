# -*- coding: utf-8 -*-
"""Windows Simulator split locale phase 2."""
import json, io, os

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'outputs', 'web', 'locales')

L = {
 'fr-FR': {"version_vsplit": "36.0 36.0", "wn_split_title": "Windows Simulator 36.0", "wn_desc_split": "Séparation terminée : Windows Simulator s’exécute sur le canal Stable à 36.0.0.", "wn_v_split": "PROJECT SPLIT", "welcome_body_vsplit": "Séparation terminée : Windows Simulator s’exécute sur le canal Stable à 36.0.0.", "app_buildinfo": "Windows Simulator", "set_buildinfo": "Windows Simulator", "v split_sub": "Stable · 36.0.0", "v split_channel": "Channel", "v split_build": "Build", "v split_repo": "Repository", "v split_info_d": "Open build info.", "wn_split_info": "Build info", "wn_split_info_d": "Shows product, channel, version and repository.", "wn_split_keep": "Features preserved", "wn_split_keep_d": "All 36.0 Beta 1 features are preserved.", "v split_c_build": "Build info"},
 'de-DE': {"version_vsplit": "36.0 36.0", "wn_split_title": "Windows Simulator 36.0", "wn_desc_split": "Aufteilung abgeschlossen: Windows Simulator läuft im Kanal Stable mit 36.0.0.", "wn_v_split": "PROJECT SPLIT", "welcome_body_vsplit": "Aufteilung abgeschlossen: Windows Simulator läuft im Kanal Stable mit 36.0.0.", "app_buildinfo": "Windows Simulator", "set_buildinfo": "Windows Simulator", "v split_sub": "Stable · 36.0.0", "v split_channel": "Channel", "v split_build": "Build", "v split_repo": "Repository", "v split_info_d": "Open build info.", "wn_split_info": "Build info", "wn_split_info_d": "Shows product, channel, version and repository.", "wn_split_keep": "Features preserved", "wn_split_keep_d": "All 36.0 Beta 1 features are preserved.", "v split_c_build": "Build info"},
 'es-ES': {"version_vsplit": "36.0 36.0", "wn_split_title": "Windows Simulator 36.0", "wn_desc_split": "División completada: Windows Simulator se ejecuta en el canal Stable con 36.0.0.", "wn_v_split": "PROJECT SPLIT", "welcome_body_vsplit": "División completada: Windows Simulator se ejecuta en el canal Stable con 36.0.0.", "app_buildinfo": "Windows Simulator", "set_buildinfo": "Windows Simulator", "v split_sub": "Stable · 36.0.0", "v split_channel": "Channel", "v split_build": "Build", "v split_repo": "Repository", "v split_info_d": "Open build info.", "wn_split_info": "Build info", "wn_split_info_d": "Shows product, channel, version and repository.", "wn_split_keep": "Features preserved", "wn_split_keep_d": "All 36.0 Beta 1 features are preserved.", "v split_c_build": "Build info"},
 'pt-BR': {"version_vsplit": "36.0 36.0", "wn_split_title": "Windows Simulator 36.0", "wn_desc_split": "Divisão concluída: Windows Simulator executa no canal Stable com 36.0.0.", "wn_v_split": "PROJECT SPLIT", "welcome_body_vsplit": "Divisão concluída: Windows Simulator executa no canal Stable com 36.0.0.", "app_buildinfo": "Windows Simulator", "set_buildinfo": "Windows Simulator", "v split_sub": "Stable · 36.0.0", "v split_channel": "Channel", "v split_build": "Build", "v split_repo": "Repository", "v split_info_d": "Open build info.", "wn_split_info": "Build info", "wn_split_info_d": "Shows product, channel, version and repository.", "wn_split_keep": "Features preserved", "wn_split_keep_d": "All 36.0 Beta 1 features are preserved.", "v split_c_build": "Build info"},
 'zh-HK': {"version_vsplit": "36.0 36.0", "wn_split_title": "Windows Simulator 36.0", "wn_desc_split": "專案拆分完成：Windows Simulator 獨立執行於 Stable 通道，版本 36.0.0。", "wn_v_split": "PROJECT SPLIT", "welcome_body_vsplit": "專案拆分完成：Windows Simulator 獨立執行於 Stable 通道，版本 36.0.0。", "app_buildinfo": "Windows Simulator", "set_buildinfo": "Windows Simulator", "v split_sub": "Stable · 36.0.0", "v split_channel": "Channel", "v split_build": "Build", "v split_repo": "Repository", "v split_info_d": "Open build info.", "wn_split_info": "Build info", "wn_split_info_d": "Shows product, channel, version and repository.", "wn_split_keep": "Features preserved", "wn_split_keep_d": "All 36.0 Beta 1 features are preserved.", "v split_c_build": "Build info"},
 'en-GB': {"version_vsplit": "36.0 36.0", "wn_split_title": "Windows Simulator 36.0", "wn_desc_split": "Project split complete: Windows Simulator runs on the Stable channel at 36.0.0.", "wn_v_split": "PROJECT SPLIT", "welcome_body_vsplit": "Project split complete: Windows Simulator runs on the Stable channel at 36.0.0.", "app_buildinfo": "Windows Simulator", "set_buildinfo": "Windows Simulator", "v split_sub": "Stable · 36.0.0", "v split_channel": "Channel", "v split_build": "Build", "v split_repo": "Repository", "v split_info_d": "Open build info.", "wn_split_info": "Build info", "wn_split_info_d": "Shows product, channel, version and repository.", "wn_split_keep": "Features preserved", "wn_split_keep_d": "All 36.0 Beta 1 features are preserved.", "v split_c_build": "Build info"},
}


def read(code):
    with io.open(os.path.join(BASE, code + '.json'), 'r', encoding='utf-8') as f:
        return json.load(f)


def write(code, data):
    with io.open(os.path.join(BASE, code + '.json'), 'w', encoding='utf-8') as f:
        f.write(json.dumps(data, ensure_ascii=False, indent=2))


def apply():
    from add_vsplit_locales import KEYS
    cur = read('en-GB')
    cur.update({k: v for k, v in KEYS['en-US'].items() if k in cur})
    write('en-GB', cur)
    for code in L:
        cur = read(code)
        cur.update({k: v for k, v in L[code].items() if k in cur})
        write(code, cur)


if __name__ == '__main__':
    apply()
