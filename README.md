# SEOUL PET CARE CITY — Nocturne Atlas 7.0

韩语信息设计网站。深炭灰背景、紫色面积比例空心圆、青蓝色长度比例胶囊、黄绿色比率位置节点。默认综合数据，另有三个独立指标模式。保留真实25区统计、地图、搜索、排序、比较、缩放、数据与海报下载。

本地运行（Node.js 24）：

```bash
npm install
npm run dev
```

打开终端显示的网址（通常http://localhost:5173/）。无需API密钥、数据库或登录。

- 构建：`npm run build`，发布文件在dist。
- 检查：`npm test`、`npm run test:ui`、`npm run test:pages`。
- 浏览器：`python scripts/test-symbol-atlas.py`，脚本沿用旧名但检查新面积/长度/位置系统，默认5179，可设置TEST_URL。
- 侧栏物理布局及三原型尺度：`python scripts/test-rail-layout.py`。
- 离线单文件：`npm run build:standalone`，然后打开exports/SEOUL_PET_CARE_CITY_REDESIGN.html。包括地图、数据、字体和官方PDF。

三套可运行综合方案：`?concept=atlas`（最终）、`?concept=spiral`、`?concept=folio`。四模式仍支持mode参数，值为combined、registered_dogs、veterinary_hospitals、hospitals_per_1000_dogs。

参考研究与五项设计比较：docs/NOCTURNE_DESIGN_REVIEW.md。测试：TEST_REPORT.md。三方案、四模式截图及SVG/PNG/PDF输出：exports/nocturne-atlas。网页review/提供完整设计比较与下载。

原始CSV、JSON、GeoJSON未修改，累计登记包含死亡个体，医院是2024年3月报告汇总，均非实时数据。官方来源与PDF复核见docs/DATA_AUDIT_20261201.md。

GitHub Pages：.github/workflows/deploy-pages.yml推送main后自动测试、构建和发布。资源采用相对路径，兼容/seoul-pet-care-city/。字体本地保存，保留SIL许可。参考艺术作品不作为网站图像素材或统计图使用。
