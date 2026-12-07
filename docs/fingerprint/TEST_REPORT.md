# 验证报告 — 2026-12-08

## 实际完成

- `npm run build`：通过，输出dist。Vite提示保留的历史Three.js分包较大；最终默认SVG图不需要WebGL。
- `npm test`：20项通过。新增真实地图投影、25区完整对应、三方案面积/长度/位置映射、零值和源坐标不变测试。
- `npm run test:ui`：通过，保留旧二维版的模式、比较、重置等回归验证。
- `npm run test:pages`：通过，构建入口、相对资源路径、原数据和报告PDF存在。
- `scripts/capture-fingerprint-prototypes.py`：三个实际1920×1080渲染，每个75项编码；无浏览器JS错误。
- `scripts/test-fingerprint.py`：21项浏览器检查通过，包括真实25区与河流、默认无连接线、选择联动、四模式、旋转无透视、标签正读、北向复位、滚轮缩放、视图复位、CSV/JSON/SVG/PNG下载、真实2022迁移案例、手机不溢出。
- `scripts/test-fingerprint-controls.py`：12项浏览器检查通过，包括搜索定位、返回、两区比较及修改、同步排序及返回、表搜索、全屏、平面地图出处、1440布局、CDP实际双指触摸缩放。

浏览器为本地Chromium，实际运行于localhost:5195。触摸由浏览器CDP输入事件测试，不是假装鼠标测试等同真机。没有进行实体iPhone/Safari测试，也没有进行用户研究。

## 数据准确性

data-integrity.json记录统计CSV、JSON、旧地图、新地图与修改前Git提交逐字节相同及SHA256。没有更改原始数量或地理坐标。全市合计612085犬、924医院；全市比例由两合计自动计算。地图25个ID与统计25个ID匹配。

面积映射采用数学积分正确的外半径公式，SVG路径为采样近似。最终日志A相对面积误差约0.00000347（约0.000347%）；B约0.000163（约0.0163%）；C长度误差为浮点精度。并未使用这类几何近似误差修改统计原值。

## 交付图

exports/fingerprint/prototype-A/B/C-1920.png；final-1920.png；mode-dogs/hospitals/ratio-1920.png；comparison-1920.png；fullscreen-1920.png；laptop-1440.png；mobile-390.png；transfer-2022-1920.png。全部来自实际浏览器。

高清海报SEOUL_CITY_FINGERPRINT.png为3600×4200，SVG包含字体与真实矢量文字/图形。下载CSV/JSON与网页同一源数据生成。

## 实际限制

OSM边界与河道未经逐坐标官方测绘核验，不能称为官方认证地图；2026地理快照与2024统计日期已分别展示。手机总览文字较小，需要缩放后精读。旋转/缩放可使图形超出视口，原视图按钮恢复完整构图。

尚未公开部署：用户明确要求公开发布先确认。旧公开链接仍为旧版本，不作为本轮验收依据；本地可发布构建已生成。确认发布后还需复核真实GitHub Pages网址及线上资源加载。
