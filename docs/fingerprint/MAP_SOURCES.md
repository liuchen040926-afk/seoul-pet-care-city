# 平面地图资料与处理

本版实际使用以下本地文件，不调用实时地图API或付费服务。

|文件|用途|来源及日期|许可/限制|
|---|---|---|---|
|data/processed/geography/districts.geojson|25区真实边界|OpenStreetMap，经Geofabrik韩国快照，2026-12-07收集；快照2026-12-06T21:21:20Z|© OpenStreetMap contributors，ODbL1.0；不是官方测绘认证|
|data/processed/geography/district-anchors.json|稳定区内位置、地理排序与编号|从相同真实边界计算内部点|计算位置不是行政中心或医院位置|
|data/processed/geography/context-clipped.geojson|真实汉江及水系|相同OSM快照，选取water/river并沿城市边界裁切|可能存在OSM记录遗漏，不声称全水系普查|
|data/processed/seoul_pet_care.json|行政区ID与统计|서울디지털재단「서울 펫 스마트라이프」，统计2024.03|与地理快照时间不同|

官方统计原文：https://saif.or.kr/research-report/2461

地理来源：https://download.geofabrik.de/asia/south-korea.html

OSM许可：https://www.openstreetmap.org/copyright

完整原始快照散列、处理步骤及来源保留在 data/geography_sources.md、data/geography_sources.csv 和 data/processed/geography/manifest.json。主图没有使用建筑高度、DEM、卫星图或三维模型；保留旧3D实验文件不代表默认主图使用这些数据。

真实地图采用同一Mercator投影与统一缩放；用于外围艺术轮廓的径向描述经过平滑，不能把外围轮廓当作地理边界或等高线。地图边界源文件逐字节未改，源文件完整性结果见 exports/fingerprint/data-integrity.json。
