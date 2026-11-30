export const metricKeys=['registered_dogs','veterinary_hospitals','hospitals_per_1000_dogs'];
export const modes=[
 {key:'combined',short:'종합 데이터',label:'SEOUL PET CARE ATLAS',unit:'',color:'#263B44',tag:'SEOUL PET CARE ATLAS',form:'세 가지 기호, 하나의 도시',explanation:'같은 자치구의 발자국·의료 노드·꽃잎이 한 묶음입니다. 발자국 1개는 등록견 1,000마리, 의료 노드 1개는 병원 1개소입니다. 꽃잎 끝의 위치는 서울 전체 비율과의 차이입니다.',limit:'25개 자치구 · 세 가지 독립 척도',legend:'발자국 = 1,000마리 · 의료 노드 = 1개소'},
 {key:'registered_dogs',short:'등록견 수',label:'반려견 등록 수',unit:'마리',color:'#8065B5',tag:'PAW FIELD',form:'발자국으로 읽는 등록견',explanation:'같은 크기의 발자국 1개는 누적 등록견 1,000마리입니다. 마지막 기호는 부분 채움으로 1,000마리 미만의 나머지를 표시합니다. 기호의 크기가 아닌 채워진 기호 수를 비교합니다.',limit:'누적 등록 수 · 사망 개체 포함',legend:'발자국 1개 = 1,000마리',sourcePage:5},
 {key:'veterinary_hospitals',short:'동물병원 수',label:'동물병원 수',unit:'개소',color:'#4387AA',tag:'MEDICAL CONSTELLATION',form:'의료 노드로 읽는 병원',explanation:'네 방향으로 열린 의료 노드 1개는 동물병원 1개소입니다. 모든 자치구는 같은 크기의 기호와 같은 배열 규칙을 사용합니다. 각 노드를 하나씩 셀 수 있습니다.',limit:'2024.03 공표 집계 · 현재 영업 명부 아님',legend:'의료 노드 1개 = 병원 1개소',sourcePage:9},
 {key:'hospitals_per_1000_dogs',short:'1,000마리당 병원',label:'등록견 1,000마리당 동물병원 수',unit:'개소',color:'#329B91',tag:'CARE BLOOM',form:'도시의 기준에서 피어나는 차이',explanation:'점선은 전체 합계로 계산한 서울 비율입니다. 꽃잎이 바깥으로 향하면 서울 비율보다 높고, 안쪽으로 향하면 낮습니다. 꽃잎 끝의 반지름 위치는 비율에 선형 비례합니다. 꽃잎 면적은 비교하지 않습니다.',limit:'병원 수 ÷ 누적 등록견 수 × 1,000',legend:'꽃잎 끝 = 비율 · 점선 = 서울 전체',sourcePage:9},
];
export const concepts={radial:{name:'다층 도시 데이터 도감',english:'RADIAL ATLAS'},bloom:{name:'도시 데이터 꽃밭',english:'DATA BLOOM'},constellation:{name:'도시 데이터 별자리',english:'URBAN CONSTELLATION'}};
export const metricModes=modes.slice(1);
