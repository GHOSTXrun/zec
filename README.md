# ZecGlyph

![ZecGlyph Logo](public/art/zecglyph.png)

[打开网页版](https://ghostxrun.github.io/zec/) · [项目 X 账号](https://x.com/ZecGlyphrun)

来源 https://www.usezetchd.fun/ （2026-12-31 北京时间）

**CA：&nbsp;&nbsp;9d255N5f3y6wSrJ9uLYVAFeVQALiAKpMS8GEYKNXpump**

## 运行

先解压整个压缩包。需要 Python 3.8 或更新版本，无需安装依赖。Windows 双击 start.bat，或在解压目录运行 `py -3 start.py`。macOS / Linux 在该目录运行 `python3 start.py`。浏览器会自动打开 http://127.0.0.1:8765/ 。保持终端开启，按 Ctrl+C 停止。请通过本地网址访问，直接打开 HTML 无法加载根路径资源。

## 内容

public 目录保存了浏览器端的 HTML、Next.js 编译脚本、CSS、字体、图标与贴图。首页 /、注册表 /runes、创世系列 /genesis、排行榜 /leaderboard、销毁 /burns、个人页 /my、发行 /launch、说明 /how 和编号详情 /rune/42 等均可直接访问。详情页使用 /rune/1 模板按编号生成，未发行编号按页面自身逻辑显示。

可试着在首页输入名字，移动鼠标、滚动查看符石及流动效果，拖动收益滑块，切换费用分配，再进入注册表点开一块符石。建议使用支持 WebGL 和硬件加速的现代浏览器，系统减少动态效果设置可能影响动画。

## 与线上环境的区别

- start.py 仅监听本机。它为详情页填充编号，并在返回发行页脚本时补入 name 和 ticker 参数逻辑。跨页面导航可回退到整页加载，切换动画和加载时序可能不同。
- 原站 /art/stone0.webp 返回 404，本包为滑块使用 /art/stone.webp 副本。
- 钱包、登记、发行和收益使用网页自带的演示数据及浏览器本地存储，不进行真实签名或交易。清除此本地站点的数据可重置演示。第三方外链需要联网。
- 不包含原始 React/TypeScript 工程、服务端源码、私有数据或第三方站点。未逐帧核对每个动画。素材和代码权利归原权利人，公开再发布前请确认授权。
