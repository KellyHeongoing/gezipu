# -*- coding: utf-8 -*-
"""从 PWA 源码生成「不含 API Key」的 www 目录，供 APK/IPA 打包使用。
用法：python build-www.py
"""
import shutil, os, sys, re

SRC = os.environ.get('GEZIPU_SRC') or os.path.dirname(os.path.abspath(__file__))
DST = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'www')

def main():
    s = open(os.path.join(SRC, 'index.html'), encoding='utf-8').read()
    # 1) 抹掉内置 Key（用正则定位声明行，脚本本身不保存任何 Key 明文）
    s, n = re.subn(r"const AI_DEFAULT\s*=\s*\{[^}]*\};",
                   "const AI_DEFAULT = { on: false, key: '', builtin: false };", s, count=1)
    if n != 1:
        print('!! 未找到 AI_DEFAULT 声明，中止以免把 Key 打进安装包'); sys.exit(1)
    # 1b) 顺手清掉源码里「内置 Key / 开箱即用」的注释，避免分享版出现误导性文字
    s = re.sub(r"/\* 内置 DeepSeek Key：开箱即用[\s\S]*?\*/\n/\* 网页版为自己使用[^\n]*\*/",
               "/* 本分享版不含任何 API Key：默认本地识别，想要云端识别请在「我的」里填自己的 Key。 */",
               s, count=1)
    s = s.replace('// 只在「用户自己的设置」上合并，绝不把内置 Key 抄进本机存储',
                  '// 只在「用户自己的设置」上合并，默认不含任何 Key', 1)
    # 2) 不再宣称「内置」：用户自己填的 Key 才显示正常状态
    s = s.replace("const cfg = { on: AI_DEFAULT.on, key: AI_DEFAULT.key, builtin: true };",
                  "const cfg = { on: AI_DEFAULT.on, key: AI_DEFAULT.key, builtin: false };", 1)
    # 3) 「我的」页 AI 状态文案：整体换掉（含 builtin 分支的三元表达式）
    old_state = """  $('#aiState').textContent = cfg.on
    ? (cfg.builtin
        ? '已内置 AI 识别 Key，开箱即用 ✅ 拍照后自动上传 DeepSeek 识别（想换成自己的 Key 可在下面粘贴）'
        : `Key 已保存在本机（${String(cfg.key).slice(0, 6)}…${String(cfg.key).slice(-4)}）· AI 已开启，拍照后自动上传识别`)
    : 'AI 已关闭，正在用手机本地识别（离线可用）。打开上面的开关即可恢复 AI 识别。';"""
    new_state = """  $('#aiState').textContent = cfg.on
    ? `Key 已保存在本机（${String(cfg.key).slice(0, 6)}…${String(cfg.key).slice(-4)}）· AI 已开启，拍照后自动上传识别`
    : '未填 Key，正在用手机本地识别（离线可用，照片不上传）。想要更准可以填自己的 DeepSeek Key。';"""
    if old_state not in s:
        print('!! 未找到 AI 状态文案块，中止（脚本需随源码更新）'); sys.exit(1)
    s = s.replace(old_state, new_state, 1)
    # 4) 输入框提示
    s = s.replace('placeholder="已有内置 Key，想用自己的就粘贴在这里"',
                  'placeholder="粘贴你自己的 DeepSeek API Key（sk-…）"', 1)
    # 写盘
    open(os.path.join(DST, 'index.html'), 'w', encoding='utf-8').write(s)
    for f in ('manifest.json', 'sw.js'):
        shutil.copy(os.path.join(SRC, f), os.path.join(DST, f))
    dst_icons = os.path.join(DST, 'icons')
    if os.path.isdir(dst_icons):
        shutil.rmtree(dst_icons)
    shutil.copytree(os.path.join(SRC, 'icons'), dst_icons)
    # 安全校验：产物里绝不允许出现 sk- 开头的 Key
    out = open(os.path.join(DST, 'index.html'), encoding='utf-8').read()
    if re_search_key(out):
        print('!! 产物中仍检测到 Key，中止'); sys.exit(1)
    print('www 已生成，无 Key 残留 ✓')

def re_search_key(t):
    import re
    return bool(re.search(r"sk-[a-zA-Z0-9]{20,}", t))

if __name__ == '__main__':
    main()
