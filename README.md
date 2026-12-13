# 格子巫 · 日用品小管家

一个**完全离线、数据只存在自己手机里**的日用品保质期管理器。拍一下包装，记下到期日；快过期时提醒你，过期了可以一键「已丢弃」，不再占着格子。

> 🔑 **本仓库不含任何 API Key。** AI 云端识别默认关闭，走手机本地 OCR（离线、照片不上传）。想要更准的识别，在 App 的「我的 → AI 识别」里粘贴**你自己的** DeepSeek Key 即可，Key 只保存在本机 localStorage。

![首页](docs/screenshots/home.png)

## 它能做什么

- 📷 **拍照录入**：一次可拍多张（正面、成分、有效期），自动分组、读出产品名 / 品牌 / 规格 / 到期日 / 类目；「原文没写的信息一律留空」，绝不编造。
- 🔗 **链接 / 文字导入**：粘贴商品页链接、App 分享文案或一段产品介绍，自动抽成待确认卡片，可逐项手改。
- ⏰ **到期提醒**：首页按到期日排序，过期 / 30 天内高亮，顶部提醒条直接告诉你哪件该处理了。
- 🚮 **已丢弃**：过期的东西点一下就收进「用完 / 丢弃的格子」，记录与照片保留，随时可恢复；和「用完了」分开统计。
- 🗂 **自定义类目**、余量进度、开封后保质期（PAO）、多张照片、搜索 / 筛选 / 排序、深色等三套主题。
- 💾 **备份与恢复**：导出 JSON 备份、自动留上一版快照，误删可回滚。
- 📴 **PWA / 离线**：加到主屏幕像原生 App 一样全屏运行，Service Worker 缓存，没网也能用。

![过期详情与已丢弃](docs/screenshots/detail.png) ![拍照识别](docs/screenshots/scan.png)

## 装到手机上

**方式一：直接装 APK（最省事）**
到 [Releases](https://github.com/KellyHeongoing/gezipu/releases/tag/v2.1) 下载 `gezipu-android-v2.1.apk`（v2.1，已签名，约 3.1 MB），安卓手机允许「安装未知来源应用」后点开即可；覆盖安装不会丢数据。

**方式二：用网页版（PWA）**
把仓库里 `index.html` + `manifest.json` + `sw.js` + `icons/` 部署到任意静态托管，用手机浏览器打开 → 「添加到主屏幕」。

**方式三：自己构建**

```bash
npm install                 # Capacitor 6 依赖
python build-www.py         # 从 index.html 生成 www/（纯静态，无 Key）
npx cap sync android        # 同步到 android/app/src/main/assets/public
cd android && ./gradlew assembleDebug
```

输出的 `android/app/build/outputs/apk/debug/app-debug.apk` 可直接安装（debug 签名）。
iOS 工程在 `ios/`，需 macOS + Xcode 打开 `ios/App/App.xcworkspace` 编译；仓库不含签名证书。

## 关于 API Key（重要）

| | 默认状态 | 说明 |
| --- | --- | --- |
| 本地 OCR | ✅ 开启 | Tesseract / 系统文本识别，完全离线，照片不上传 |
| AI 云端识别 | ❌ 关闭 | 需自己在「我的 → AI 识别」粘贴 DeepSeek Key（`sk-…`）并打开开关 |

- 代码里的 `AI_DEFAULT = { on: false, key: '', builtin: false }` 是空的，不存在内置 Key。
- 填了 Key 之后请求直接从手机发往 `api.deepseek.com`，只发送你拍的那张压缩后的图片；Key 存本机，**不会**写进代码或备份文件以外的任何地方。
- 不填 Key 也能用全部核心功能，只是识别准确率依赖本地 OCR。

## 隐私与存储

- 无后端、无账号、无埋点，所有数据都在浏览器 / WebView 本机。
- 元数据存 `localStorage`，照片存 **IndexedDB**（按内容哈希去重），所以几十张大图也不会把 5MB 的 localStorage 撑爆。
- 启动时会申请 `navigator.storage.persist()`，尽量减少系统自动清理。

## 技术栈

单文件 HTML（原生 JS + CSS 变量主题）+ Canvas 压缩 + IndexedDB + Service Worker + Capacitor 6（Android / iOS 壳）。没有框架、没有构建步骤、没有依赖注入。

## 目录

```
index.html            主程序（单文件，PWA 源码）
manifest.json / sw.js   PWA 配置与离线缓存
www/                   Capacitor 用的静态产物（由 build-www.py 生成）
android/               Capacitor 安卓工程
ios/                   Capacitor iOS 工程（需 Mac 编译）
icons/                 应用图标
docs/screenshots/      界面截图
build-www.py           从源码生成 www（不会写入任何 Key）
```

## License

MIT — 随便改，随便用，记得留个版权声明就好。
