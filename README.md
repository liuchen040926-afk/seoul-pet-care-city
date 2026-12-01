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
