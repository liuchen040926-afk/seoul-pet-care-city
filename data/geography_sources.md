# 3D 서울 지도 — 데이터 출처·범위·한계

수집일: 2026-12-07. 반려견·병원 통계 기준(2024.03)과 지리자료 시점은 다릅니다.

## 구현된 지리자료

- 건물·도로·하천·공원·교량: OpenStreetMap을 Geofabrik의 South Korea PBF로 다운로드해 서울 범위로 추출. 원본 URL: https://download.geofabrik.de/asia/south-korea-latest.osm.pbf . 라이선스: Open Database License 1.0, https://www.openstreetmap.org/copyright . 객체의 OSM ID, 이름, height 원문, 층수 원문을 보존. 지리 편집자료이며 각 건물이 독립 실측된 자료는 아님.
- 지형: AWS Open Data Terrain Tiles, https://registry.opendata.aws/terrain-tiles/ . Terrarium PNG, z10, 서울 범위 6개 타일을 로컬 저장. 원본은 data/raw/geography/dem/. 좌표는 WGS84, 고도 단위 m. RGB를 R×256+G+B/256−32768로 복호화. 서울 위도 z10 픽셀 간격 약120m. 161×161 표시 격자는 추가 정확도를 만들지 않음. 수직 과장 1배. 원자료 조합: Mapzen/USGS SRTM·GMTED2010 등. 이 개별 타일의 픽셀별 원천 또는 수직 오차를 독립 확인하지 못했으므로 정밀 측량·교량 상판 높이·건물 바닥 고도로 사용 불가. 귀속 원문: https://github.com/tilezen/joerd/blob/master/docs/attribution.md . 지구 외 지역 공급자 목록은 보존하되 서울 데이터로 오인하지 않음.
- 행정구역: 25구는 같은 통계 코드로 연결. PBF에서 서울 내 admin_level=6의 25구가 모두 검출되면 해당 OSM 경계를 사용, 미완성일 경우 기존 KOSTAT 2013 단순화 경계로 대체. 실제 사용한 경계와 검출 수는 data/processed/geography/manifest.json에 기록. OSM 경계는 한국 정부의 최신 공인 경계 측량본으로 인증하지 않음. 원래 SVG 지도의 KOSTAT 2013 경계는 그대로 유지.

## 건물 높이의 처리

height에 양의 수치가 명시된 건물만 입체화. ft는0.3048을 곱해 m로 변환. 파싱 불가·미기재 값은 null. building:levels는 원문 보존하되 높이로 환산하지 않음. 높이 미기재 건물은 실제 윤곽의 평면만 표시. 숫자 높이를 임의로 주거나 랜덤 건물을 생성하지 않음. 실제 지붕 형상·재료는 확보하지 못했으므로 수직 압출 외피로 표현하며 사진측량 모델과 구별.

## 좌표·성능·표시

모든 레이어는 EPSG:4326 경위도에서 같은 Web Mercator 평면으로 옮겨 중심을 서울시청 인근에 두고, 중심 위도의 cos 계수로 국지 축척을 정규화. 축척은 서울 범위에서 미세하게 달라지므로 측량 도구가 아님. 좌표 변환과 고도 표본은 src/twin/geo.mjs에 공개. 물리 높이는 km 단위로 정확히1000분의1, 추가 과장 없음.

LOD는 구별 실제 footprint 중 높이 태그와 실제 평면면적 순으로 최대350개를 선택. 랜덤 표본·가상 건물 없음. 구 선택 시 해당 구 전체 로컬 세부 청크를 불러옴. 지리·모형 모드는 동일한 지오메트리를 사용하고 재질만 변경. 컨텍스트 도로는 motorway/trunk/primary/secondary와 교량, 모든 작은 골목까지 완전한 망은 아님. 교량의 위치·선형은 실제 OSM, 교각·상판 높이는 미확보이므로 추정해 만들지 않음. 하천과 공원 역시 OSM 누락 가능.

## 플랫폼 평가 (접속 응답 원문과 결과: data/raw/geography/platform-assessment.json)

| 플랫폼 | 평가 | 본 구현 |
|---|---|---|
| VWorld https://www.vworld.kr/ | 조사 시 홈페이지503. 공식 3D/API 이용은 승인·서비스키·허용 도메인과 이용조건 확인 필요 | 임의 키 발급·타 사이트 키 사용 없음; 모델 미확보 |
| NGII https://www.ngii.go.kr/ | 홈페이지 응답이 짧은 안내페이지. 정밀 수치지도·건물·DEM 개별 상품의 다운로드·재배포 허가 미확보 | 공식 정밀 측량자료라는 표시 금지 |
| Seoul Open Data https://data.seoul.go.kr/ | 포털 접근. 각 데이터셋마다 범위·갱신일·라이선스 확인 필요; 이 작업에서 도시 전체 공식 3D 파일은 확보하지 못함 | 기존 통계와 구분 |
| 공공데이터포털 https://www.data.go.kr/ | 포털 접근. 인증키·신청이 필요한 공간정보 서비스를 공개 저장소 키 없이 이용해야 함 | 미승인 키 삽입 없음 |
| S-Map https://smap.seoul.go.kr/ | 서비스 접근. 웹에서 보이는3D가 재배포 허가를 뜻하지 않음. 다운로드·자산재사용 승인이 확인되지 않음 | 화면 스크래핑·비공개타일 추출 없음 |
| OpenStreetMap | ODbL 다운로드·추출 가능 | PBF 로컬 스냅샷 사용, OSM 귀속 표시 |
| Overture https://docs.overturemaps.org/guides/buildings/ | ODbL 등의 원천 라이선스·출처 배열·height 필드 평가. 같은 건물의 중복 통합과 높이 실측 보증이 추가 필요 | 이 버전에 사용하지 않음 |
| Cesium https://cesium.com/platform/cesiumjs/ | CesiumJS 자체는 렌더러. 고정밀 지형·3D Tiles 데이터 사용권이 자동 제공되지 않음 | 계정·토큰 없는 로컬 Three.js 선택 |
| Google Photorealistic 3D Tiles https://developers.google.com/maps/documentation/tile/3d-tiles | API key·Google Cloud billing 및 약관 필요. 임의 영구 캐싱·GitHub 자산복제 금지 | 결제·키 미제공; 사용·다운로드 안 함 |
| AWS/Mapzen DEM | 공개 타일·귀속 문서 접근 확인 | PNG 보존, 고도 복호화, 지형 메쉬 사용 |

## 명시적으로 미완료인 자료와 검증

- 정부 인증 고정밀 최신25구 경계, 모든 건물의 실측 높이, 지붕·외벽 실제 형상: 미확보.
- 교량의 고도·교각 모델, 도로 입체 고도와 터널 연결 상세: 미확보.
- 정밀 지형 오차·수직 기준면 검증: 미완료.
- 합법 재배포 승인이 확인된 위성영상, 서울 전체 공식3D Tiles 또는 Google 사진측량 타일: 미확보.
- 건물·지표·교량 하나하나를 공식 측량 자료와 비교하는 독립 정확도 검사: 미완료. 공식 자료와 정확히 일치하는 고정밀 디지털 트윈이라고 주장하지 않음.

따라서 본 결과물은 **실제 공개 지리자료 기반 3D 지도**입니다. 현재 조건에서 고정밀 실측 디지털 트윈 요구사항 전체를 충족했다고 표기하지 않습니다. 모든 미확보 항목을 UI 자료 설명에서도 확인할 수 있습니다.
