# SEOUL PET CARE CITY — Light Atlas 8.0

按用户截图恢复暖白、英文衬线标题、紫蓝青配色，保留最新四模式与全部功能。旧版截图对应Git提交9bca8f5；本次是视觉恢复，不改变真实数据和统计尺度。

Node.js24下运行：

```bash
npm install
npm run dev
```

打开终端中的本地地址。构建`npm run build`，发布目录dist，无需API密钥、数据库或登录。离线完整文件：exports/SEOUL_PET_CARE_CITY_REDESIGN.html。

四模式为综合、登记犬、动物医院、每千犬医院。综合图按截图恢复双层径向柱形＋青色比率折线；两柱层独立刻度，线表示地区差异。三个独立模式保留准确面积比例圆、长度比例胶囊和比率位置节点。三构图参数：?concept=atlas（默认）、?concept=spiral、?concept=folio。

数据未改：data/processed。旧版定位和恢复说明：docs/LIGHT_RESTORE.md。原始数据说明：docs/DATA_AUDIT_20261201.md。测试报告：TEST_REPORT.md。截图与导出：exports/light-atlas。网站review/提供比较、截图和海报下载。

检查：npm test、npm run test:ui、npm run test:pages。浏览器测试请先运行`npm run dev -- --port 5180`，再执行python scripts/test-symbol-atlas.py及scripts/test-rail-layout.py。前者可用TEST_URL指定其他服务。

生成离线文件：npm run build:standalone。GitHub Pages工作流位于.github/workflows/deploy-pages.yml，资源支持/seoul-pet-care-city/子路径。字体本地保存并保留SIL许可。

### 三维地图（2026-12-07）

中心增加基于真实 OSM 地理快照和 DEM 的 Three.js 三维地图；无需API密钥。`2D` 可随时返回原地图，`지리 / 모형` 切换地理色与白色沙盘材质，`크게 보기` 放大查看，`위에서 / 입체 / ↻ / ＋ / − / 전체` 操作视角，Esc退出大图。右上角返回键撤回状态与视角操作。

建筑只在原数据存在明确height标签时立体显示，层数不换算高度；其余为平面轮廓。公开数据地图不能宣称为完整实测数字孪生。统计日期与地理日期不同。详见 `data/geography_sources.md`、`data/geography_sources.csv` 和 `data/processed/geography/manifest.json`。

本地运行仍为 `npm install`、`npm run dev`；发布仍使用现有 GitHub Pages 工作流。

地理数据检查：`node scripts/validate-geography.mjs`。Three.js为动态加载；整市先加载实际建筑轮廓的LOD，选择一个区后加载其本地详细文件。无显卡或WebGL失败时，点击 `2D 지도 사용` 使用备用地图。原始PBF保存在工作环境 `/workspace/seoul-geography-research/south-korea-20261207.osm.pbf`，不复制进网页发布文件；其SHA-256在manifest中，重取脚本为 `scripts/download-geography-pbf.py`。二次加工脚本需Python的osmium和shapely。

## SEOUL PET CARE SPHERE 本地审阅版

此目录是独立的三维数据装置版本。2026-12-08按用户提供网页链接的要求，发布B方案到现有GitHub Pages；实际部署结果以GitHub Actions为准。

运行：`npm install`，然后 `npm run dev -- --port 5193`。本机浏览器打开 `http://localhost:5193/`。此localhost地址只在运行项目的同一台电脑可用，不是已发布网址。

- `/`：最终B方案；`?prototype=A` / `?prototype=C`：其他两个实际原型。
- `?case=registration-2022`：独立2022登记犬/登记猫真实数据验证案例。
- `?experience=atlas&map=2d`：原二维统计图及原地图工具。
- `npm run build`：生成发布文件dist；`npm test`、`npm run test:ui`、`npm run test:pages`执行检查。
- 设计规则：SPHERE_DESIGN_RULES.md；发展过程与AI协作：SPHERE_DESIGN_PROCESS.md；截图、测试和渲染记录：exports/sphere/。

PNG按钮在3D模式保存真实渲染海报，SVG保留二维矢量统计图。低性能设备可选低性能模式或2D备用。模型保持地理比例，缺失建筑高度不估算；高精度实测数字孪生仍未实现。
