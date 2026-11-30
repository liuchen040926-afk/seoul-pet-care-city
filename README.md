# SEOUL PET CARE CITY — Geometric Atlas 6.0

韩语交互信息设计网站。已移除爪印和医疗十字矩阵，默认综合图以25个复合几何单元呈现三个指标。保留真实25区数据、地图、四模式、排序、搜索、比较、缩放和下载。

本地运行（Node.js 24）：

```bash
npm install
npm run dev
```

打开终端显示的网址，通常是http://localhost:5173/。构建：`npm run build`，发布文件在dist。无需数据库、登录或API密钥。离线文件在`exports/SEOUL_PET_CARE_CITY_REDESIGN.html`。

三个综合方案：`?concept=fold`（最终）、`?concept=lens`、`?concept=index`。在1920×1080浏览器渲染并比较后，对A继续深化，并非直接部署第一版。

`docs/GEOMETRIC_ATLAS_REVIEW.md`记录参考图研究、三个方案自评、统计尺度及修改依据。`TEST_REPORT.md`记录本次测试。截图、真实SVG/PNG/PDF海报与机器测试结果在`exports/geometric-atlas/`。网站`review/`可查看和下载。

测试：`npm test`、`npm run test:ui`、`npm run test:pages`。浏览器：`python scripts/test-symbol-atlas.py`（沿用旧脚本名，已改为几何结构测试，默认5178端口，可通过TEST_URL更改）。离线：`npm run build:standalone`再运行`python scripts/test-offline.py`。

原CSV、JSON、GeoJSON完全未改。累计登记犬仍包含死亡个体，医院数为2024年3月历史口径。原报告见data/raw/report-2024，复核说明见docs/DATA_AUDIT_20261201.md。图形长度、角度和位置使用各自独立尺度，不比较面积或合并不同单位。

GitHub Pages工作流在`.github/workflows/deploy-pages.yml`。相对资源路径支持/seoul-pet-care-city/子目录。字体本地保存，保留SIL许可。A2 PNG为3600×5092（约218ppi），可编辑矢量使用SVG。
