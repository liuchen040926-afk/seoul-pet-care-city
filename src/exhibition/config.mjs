export const metricKeys=['registered_dogs','veterinary_hospitals','hospitals_per_1000_dogs'];
export const modes=[
 {key:'combined',short:'전체 데이터',label:'SEOUL PET CARE ATLAS',unit:'',color:'#EEEAE2',tag:'서울 25구 · 세 가지 척도',form:'하나의 구, 세 가지 시각',explanation:'보라 원의 면적은 등록견 수, 청파랑 캡슐의 길이는 병원 수, 연두 노드의 위치는 1,000마리당 병원 수입니다. 같은 구의 세 지표가 한 묶음입니다. 서로 다른 단위는 합산하지 않습니다.',limit:'25개 자치구 · 2024.03',legend:'면적 · 길이 · 위치'},
 {key:'registered_dogs',short:'등록견 수',label:'반려견 등록 수',unit:'마리',color:'#B6A0D8',tag:'등록견 · 비례 원형',form:'원의 면적으로 읽는 등록견',explanation:'원 테두리의 중심선이 둘러싼 면적이 누적 등록견 수에 비례합니다. 반지름은 수량의 제곱근에 비례하며, 선의 두께는 수량을 나타내지 않습니다. 모든 구에 같은 면적 척도를 적용합니다.',limit:'누적 등록 수 · 사망 개체 포함',legend:'원 면적 ∝ 등록견 수',sourcePage:5},
 {key:'veterinary_hospitals',short:'동물병원 수',label:'동물병원 수',unit:'개소',color:'#77BFCC',tag:'병원 · 방사형 캡슐',form:'캡슐의 길이로 읽는 병원',explanation:'같은 시작선에서 뻗는 캡슐의 전체 길이가 병원 수에 선형 비례합니다. 폭은 일정합니다. 둥근 끝 부분도 전체 길이에 포함합니다. 병원 규모와 진료 능력은 나타내지 않습니다.',limit:'2024.03 공표 집계 · 현재 영업 명부 아님',legend:'캡슐 길이 · 0–100개소',sourcePage:9},
 {key:'hospitals_per_1000_dogs',short:'1,000마리당 병원 수',label:'등록견 1,000마리당 동물병원 수',unit:'개소',color:'#C5D47F',tag:'비율 · 기준과 지역 차이',form:'서울의 기준과 비교하는 위치',explanation:'노드의 반지름 위치는 비율에 선형 비례합니다. 점선은 전체 합계로 계산한 서울 비율입니다. 기준보다 높으면 채운 노드, 낮으면 빈 노드입니다. 연결선은 기준과의 차이이며 시간 흐름을 뜻하지 않습니다.',limit:'병원 수 ÷ 누적 등록견 수 × 1,000',legend:'위치 · 0–2.50개소',sourcePage:9},
];
export const concepts={atlas:{name:'야간 도시 도감',english:'NOCTURNE ATLAS'},spiral:{name:'나선형 도시 기록',english:'ORBITAL INDEX'},folio:{name:'지도와 데이터 조판',english:'CITY FOLIO'}};
export const metricModes=modes.slice(1);
