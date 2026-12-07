# 三维数据装置测试报告

审阅版：2026-12-07。未对外部署。

## 已实际执行

- `npm run build`：Vite构建通过，生成dist，包含本地城市和统计快照。
- `npm test`：17项通过，涵盖统计计算、共同排名、全市加权比率、历史记录、地理投影、三项独立映射、独立2022数据集和裁切策略。
- `npm run test:ui`：旧版二维备用的四模式、地区比较、搜索入口、重置及数据编码检查通过。
- `npm run test:pages`：发布路径、资源、原始数据和来源PDF检查通过。
- `npm run validate:geography`：25区代码、地理文件、建筑高度策略和DEM样本检查通过。
- `scripts/capture-sphere-prototypes.py`：A/B/C均由Chromium WebGL实际渲染，1920×1080，三方案无pageerror；各自另有正视截图。
- `scripts/test-sphere.py`：读取Three.js实际实例矩阵，验证全部75个值对应的几何长度/位置；正视25区标签；单指标只保留对应25个实例；真实射线拾取；三种相机视角；拖动与自动旋转停止；全屏进入/退出；返回恢复3D；排序、韩语搜索、比较及SVG/PNG/CSV/JSON下载；1920/1440/390布局；另一真实数据集。
- `scripts/capture-sphere-final.py`：最终配色、城市裁切和布局截图。一次样本约149个绘制调用、约39.9万三角形，具体见exports/sphere/render-profile.json，不冒充全机型性能基准。

## 数据与边界

2024统计CSV、JSON及原2D地图GeoJSON保持原样。中心3D仍使用已有OSM/DEM来源、缺失楼高为平面，未经逐栋实测核验。城市上下文先与真实行政区并集求交，地形三角形再沿同一边界求交，去除矩形地板；地形边缘新增顶点只从原DEM插值，不宣称高程精度提高。

## 验证范围与限制

浏览器为实际Chromium与软件WebGL2，检查了桌面及手机尺寸，不代表已在所有真实GPU、iPhone或普通笔记本硬件上实测。真实触摸设备未接入；已通过Chromium触摸仿真检查单指旋转、双指缩放，并验证正视缩放撤回和强制关闭WebGL后的2D备用。仿真结果见exports/sphere/supplement-report.json，仍不等同于真实iPhone/GPU硬件测试。API密钥和付费服务均未引入。

新版本仅在本地执行；按用户要求，必须确认后才能更新公开GitHub Pages。因此没有宣称新版部署链接已验证。原有发布版本保留。
