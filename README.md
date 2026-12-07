# SEOUL PET CARE CITY — 二维统计图＋城市地图

当前默认版本按最新要求恢复：紫色登记犬柱形、蓝色医院柱形、青绿色比例折线；保留原来的真实城市地图、汉江、道路与地图操作。外围统计图不再使用三维胶囊或数据球体。

运行：`npm install` 后执行 `npm run dev`。构建：`npm run build`，输出 `dist`。需要 Node.js24。当前只完成本地修改，没有公开覆盖旧站。

默认 `/` 为恢复版；`?experience=fingerprint` 保留城市指纹实验；`?experience=sphere` 保留旧三维实验；`?experience=atlas&map=2d` 为纯二维备用地图。25区统计和来源没有更改。

恢复版截图和测试：`exports/restored-2d/`。测试脚本 `scripts/test-restored-2d.py` 默认连接 `localhost:5195`。地图仍使用现有WebGL渲染，外围统计全部由SVG绘制；不能把地图的3D按钮误解为统计图仍为3D。

下方保留前版设计过程说明作档案，默认入口以本段说明为准。

---

# SEOUL PET CARE CITY — CITY DATA FINGERPRINT

本版是暖白、纯平面SVG城市数据指纹。保留25区真实统计、地图、四模式、搜索、选择、比较、排序、返回、CSV/JSON及SVG/PNG导出。没有三维透视。

## 本地运行

安装 Node.js 24.15–24.x 后，在项目文件夹打开终端：

```bash
npm install
npm run dev
```

打开终端显示的 localhost 地址。构建：`npm run build`；生成的 `dist` 是可发布文件。不要双击 index.html，需要本地服务器。

- 默认 `/`：最终方案 A。
- `?design=B`：花瓣方案。
- `?design=C`：年轮方案。
- `?case=registration-2022`：另一组真实资料验证。
- `?experience=atlas&map=2d`：保留的旧二维版。
- `?experience=sphere`：保留的旧三维实验。

拖动平面旋转，滚轮或双指缩放。选择区后显示连接线；再点同区或空白取消。北向、原视图、返回和全屏位于界面。手机先看总览，放大后精读。

## 文件与验证

- 最终截图、三原型、四模式、高清海报：`exports/fingerprint/`。
- 平面地图资料：`docs/fingerprint/MAP_SOURCES.md`。
- 数学映射：`docs/fingerprint/DESIGN_RULES.md`。
- 设计过程、失败方案与取舍：`docs/fingerprint/DESIGN_PROCESS.md`。
- 测试：`docs/fingerprint/TEST_REPORT.md`。
- 真实统计、原始报告、来源和验证：`data/`；没有改写统计数据。
- 平面地图：`data/processed/geography/districts.geojson`，OSM贡献者资料；不是官方测绘认证。地理2026.12、统计2024.03。

```bash
npm test
npm run test:ui
npm run test:pages
```

浏览器检查需Python Playwright及Chromium；先 `npm run preview -- --port 5195`，然后 `python scripts/test-fingerprint.py`、`python scripts/test-fingerprint-controls.py`、`python scripts/capture-fingerprint-prototypes.py`。脚本默认本地Chromium路径 `/usr/bin/chromium`。

## GitHub Pages

现有 `.github/workflows/deploy-pages.yml` 从源码安装并构建。相对资源路径支持项目子目录。确认发布后再推送到正式仓库发布分支，在仓库 Settings → Pages 选择 GitHub Actions。不要把 node_modules、.env 或本地缓存上传。

本轮没有公开发布或覆盖旧站。不要把旧站链接当作本版已上线的证明。无付费接口、登录、数据库或API密钥要求。
