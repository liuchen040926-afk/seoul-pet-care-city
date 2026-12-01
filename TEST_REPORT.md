# 浅色恢复版8.0测试报告

2026-12-01。参照用户截图定位旧版9bca8f5，恢复暖白、衬线标题与紫蓝青配色。综合图恢复截图的双层径向柱形与青色比率折线，保留四模式；三个独立模式继续使用面积圆、长度胶囊和比率节点。

实际执行：npm test（7项），npm run test:ui，python scripts/test-rail-layout.py，python scripts/test-symbol-atlas.py，python scripts/capture-nocturne-posters.py，npm run build:standalone，python scripts/test-offline.py，python scripts/test-touch.py，npm run build，npm run test:pages。

- 三套浅色可运行构图各25区、75项数据编码、25个真实地图区。
- 逐一核对150项摘要及排名，综合柱长分别为70×登记数/40,000与40×医院数/100，比率点半径为230+38×比率/2.50。独立模式中实际SVG圆的半径平方与登记数成比例，胶囊height与医院数成比例，比率位置使用统一尺度。
- 首尔1.51的显示值以924÷612085×1000完整精度计算，城市合计不进入25区排名。
- 四模式、正反向排序、综合三项排序键、搜索、地图/图形/键盘选择、悬停、两区比较及差值、表格、缩放、重置和来源。
- 四模式真实触发SVG/PNG/CSV/JSON下载，单模式不含其他两项数值；另测A2及16:9SVG/PNG。正方形海报图例与来源不重叠。
- 1920×1080、1440×900、1280×720、768×1024、390×844无横向页面溢出、25个外圈区名不重叠。桌面主SVG高度80%以上。
- 三桌面尺寸×四模式×首尔/江南两范围，共24种侧栏状态，表格和下载按钮均在页脚上方。
- 离线四模式、地图、嵌入PDF、SVG/PNG/JSON；触摸地图、阅读弹窗及80%缩放均通过。
- 没有未捕获浏览器异常。CSV/JSON/GeoJSON SHA256保持不变。

证据在exports/light-atlas。原型五项设计比较沿用docs/NOCTURNE_DESIGN_REVIEW.md；本次恢复记录见docs/LIGHT_RESTORE.md。学校信息只在底部出现。统计仍是2024年3月历史口径。A2 PNG约218ppi；PDF为高清图像版，可编辑矢量使用SVG。
