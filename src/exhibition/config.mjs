export const metricKeys=['registered_dogs','veterinary_hospitals','hospitals_per_1000_dogs'];
export const modes=[
 {key:'combined',short:'종합 데이터',label:'SEOUL PET CARE ATLAS',unit:'',color:'#263B44',tag:'COMPOSITE GEOMETRY',form:'하나의 구, 하나의 복합 윤곽',explanation:'25개 구를 복합 기하 단위로 비교합니다. 보라색과 파란색은 각기 다른 수량 척도, 청록색은 독립 비율 척도입니다. 면적이나 서로 다른 단위의 합을 비교하지 않습니다.',limit:'25개 자치구 · 서로 다른 세 척도',legend:'같은 구의 세 지표를 한 단위로'},
 {key:'registered_dogs',short:'등록견 수',label:'반려견 등록 수',unit:'마리',color:'#8065B5',tag:'RADIAL ENVELOPE',form:'연속된 외곽으로 읽는 수량',explanation:'각 구의 기하 단위는 같은 각도 폭입니다. 공통 시작 반지름에서 끝까지의 길이가 등록견 수에 선형 비례합니다. 면적 비례 그래프가 아닙니다.',limit:'누적 등록 수 · 사망 개체 포함',legend:'길이: 0–40,000마리',sourcePage:5},
 {key:'veterinary_hospitals',short:'동물병원 수',label:'동물병원 수',unit:'개소',color:'#4387AA',tag:'ANGULAR SECTIONS',form:'분절된 곡면으로 읽는 병원',explanation:'고리 하나는 자치구 하나입니다. 공통 시작점에서의 회전 각도가 병원 수에 비례합니다. 반지름이 다르므로 곡선의 물리적 길이가 아닌 각도를 비교합니다.',limit:'2024.03 공표 집계 · 현재 영업 명부 아님',legend:'각도: 0–100개소',sourcePage:9},
 {key:'hospitals_per_1000_dogs',short:'1,000마리당 병원',label:'등록견 1,000마리당 동물병원 수',unit:'개소',color:'#329B91',tag:'RELATIVE CONTOUR',form:'서울 기준을 가로지르는 윤곽',explanation:'점선은 합계로 계산한 서울 비율입니다. 윤곽 끝의 반지름은 비율에 선형 비례합니다. 바깥쪽은 기준 초과, 안쪽은 기준 미만입니다. 면적은 수량을 나타내지 않습니다.',limit:'병원 수 ÷ 누적 등록견 수 × 1,000',legend:'끝 위치: 0–2.50개소',sourcePage:9},
];
export const concepts={fold:{name:'접힌 도시 도감',english:'FOLDED ATLAS'},lens:{name:'도시의 복합 단면',english:'LENS / SECTION'},index:{name:'지도와 기하 색인',english:'MAP / CONTOUR'}};
export const metricModes=modes.slice(1);
