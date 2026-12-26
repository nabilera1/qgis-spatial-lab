# 2차시. 좌표계(CRS)와 배경지도 활용

## 🎯 학습 목표
1. **지리좌표계(Geographic CRS)**와 **투영좌표계(Projected CRS)**의 차이를 이해하고 구분할 수 있다.
2. 한국 공간데이터 실습에서 가장 자주 쓰이는 4대 EPSG 코드(`4326`, `3857`, `5179`, `5186`)의 용도를 설명할 수 있다.
3. **QuickMapServices** 플러그인을 설치해 OpenStreetMap 및 브이월드(VWorld) 배경지도를 불러올 수 있다.

---

## 1. 둥근 지구를 평면에 펼치는 법: 좌표계(CRS)

지구는 둥근 3차원 구(타원체)이지만, 우리가 보는 모니터와 종이 지도는 평평한 2차원입니다. 귤 껍질을 찢지 않고 평평하게 펼치면 어딘가는 늘어나거나 왜곡되듯이, 지도 역시 목적에 따라 **좌표계(CRS, Coordinate Reference System)**를 다르게 선택해야 합니다.

![지리좌표계와 투영좌표계 비교](https://raw.githubusercontent.com/nabilera1/qgis-spatial-lab/main/docs/images/ch02_crs_projection.png)

### 꼭 알아야 할 한국 실무·수업용 핵심 EPSG 코드 4가지

| EPSG 코드 | 좌표계 이름 | 유형 및 단위 | 언제 쓰나요? |
| :---: | :--- | :--- | :--- |
| **EPSG:4326** | WGS 84 | 지리좌표계 (**도, °**) | GPS 위경도, 공공데이터 CSV, 전 세계 공통 저장 표준 |
| **EPSG:3857** | WGS 84 / Pseudo-Mercator | 투영좌표계 (m, 고위도 왜곡) | 구글 지도, OpenStreetMap, 웹지도(Web Map) 배경용 |
| **EPSG:5179** | Korea 2000 / Unified CS | 투영좌표계 (**미터, m**) | **대한민국 전국 단위** 거리·면적 계산 및 버퍼 분석 (네이버·공공데이터 표준) |
| **EPSG:5186** | Korea 2000 / Central Belt 2010 | 투영좌표계 (**미터, m**) | **수도권·중부권 및 전국 지자체** 정밀 행정·지적 분석 표준 |

!!! warning "초보자가 가장 많이 하는 실수: '정의' vs '재투영'"
    * **좌표계 설정(Set CRS / 정의):** 데이터의 실제 좌표 숫자는 그대로 두고, 이름표만 바꾸는 것입니다. 원래 `EPSG:4326`(위경도)인 데이터를 강제로 `EPSG:5179`로 이름표만 바꾸면 지도가 엉뚱한 곳으로 날아갑니다!
    * **레이어 재투영(Reproject Layer):** 수학 공식을 이용해 실제 좌표 숫자를 새 좌표계에 맞게 **진짜로 변환**하는 작업입니다. 거리(m)나 면적(m²) 분석을 위해 `4326 → 5179`로 바꿀 때는 반드시 **재투영(다른 이름으로 저장 시 CRS 변경)**을 해야 합니다.

---

## 2. 따라하기 실습: 배경지도(VWorld / OSM) 띄우기

빈 흰 화면에 점만 찍으면 여기가 어느 동네인지 알 수 없습니다. QGIS 플러그인을 이용해 최신 한국 배경지도를 깔아보겠습니다.

### Step 1. QuickMapServices(QMS) 플러그인 설치
1. 상단 메뉴 `[플러그인] → [플러그인 관리 및 설치]`를 클릭합니다.
2. 검색창에 `QuickMapServices`를 입력하고 **플러그인 설치**를 누릅니다.
3. 설치가 끝나면 상단 메뉴 `[웹] → [QuickMapServices] → [Settings]`로 들어갑니다.
4. `More services` 탭을 클릭한 뒤 **`Get contributed pack`** 버튼을 누르고 저장(Save)합니다. (이 과정을 거쳐야 한국 브이월드, 카카오, 위성영상 등 수십 개의 배경지도가 활성화됩니다!)

### Step 2. OpenStreetMap과 VWorld 배경지도 불러오기
1. `[웹] → [QuickMapServices] → [OSM] → [OSM Standard]`를 클릭해 세계 지도를 띄웁니다.
2. 마우스 휠로 대한민국(예: 경상남도 김해시)을 확대합니다.
3. `[웹] → [QuickMapServices] → [VWorld]` 메뉴에서 **VWorld Street(일반지도)** 또는 **VWorld Satellite(위성영상)**을 추가해 비교해 봅니다.

### Step 3. 실시간 좌표계 변환(OTF) 확인하기
* 오른쪽 하단 상태표시줄의 `EPSG:3857` 버튼을 클릭해 프로젝트 좌표계를 `EPSG:5179`로 바꿔보세요.
* QGIS는 서로 다른 좌표계를 가진 레이어가 들어와도 화면상에서 자동으로 겹쳐 보여주는 **OTF(On-The-Fly) 실시간 투영** 기능을 지원합니다. 단, 화면에 겹쳐 보일 뿐 실제 데이터 파일의 좌표계가 바뀐 것은 아니므로 공간분석 전에는 반드시 각 레이어의 좌표계를 통일해야 합니다.

---

## 📝 2차시 핵심 확인 퀴즈 (6문항)

**Q1. GPS 수신기나 공공데이터 CSV 파일에 기록된 '위도 35.23°, 경도 128.88°' 같은 전 세계 표준 지리좌표계의 EPSG 코드는 무엇인가요?**
1. EPSG:4326
2. EPSG:3857
3. EPSG:5179
4. EPSG:5186

<details>
<summary>정답 및 해설 보기</summary>
<p><strong>정답: 1번 (EPSG:4326)</strong><br>
EPSG:4326은 WGS 84 타원체 기반의 지리좌표계로, 위도와 경도를 도(Degree) 단위로 표현하는 전 세계 GPS 표준입니다.</p>
</details>

**Q2. 학교 주변 '반경 500m' 이내의 편의점을 찾기 위해 버퍼(Buffer) 분석을 하려고 합니다. 어떤 유형의 좌표계로 변환(재투영)한 뒤 분석해야 정확한가요?**
1. 도(Degree) 단위의 지리좌표계 (EPSG:4326)
2. 미터(Meter) 단위의 한국 투영좌표계 (EPSG:5179 또는 EPSG:5186)
3. 좌표계는 분석 결과와 전혀 상관없다.
4. 이미지 픽셀 좌표계

<details>
<summary>정답 및 해설 보기</summary>
<p><strong>정답: 2번 (EPSG:5179 또는 EPSG:5186)</strong><br>
지리좌표계(4326)에서 버퍼 거리에 500을 입력하면 '500m'가 아니라 '500도'(지구 한 바퀴 이상!)로 계산되는 치명적 오류가 발생합니다. 거리·면적 분석은 반드시 미터 단위의 투영좌표계에서 수행해야 합니다.</p>
</details>

**Q3. OpenStreetMap, 구글 지도 등 전 세계 웹지도(Web Map) 서비스에서 화면 표시용으로 가장 널리 쓰는 웹 메르카토르 좌표계 코드는?**
1. EPSG:4326
2. EPSG:3857
3. EPSG:5174
4. EPSG:2097

<details>
<summary>정답 및 해설 보기</summary>
<p><strong>정답: 2번 (EPSG:3857)</strong><br>
EPSG:3857(Web Mercator)은 웹 브라우저에서 지도를 타일 형태로 빠르게 띄우는 표준이지만, 극지방으로 갈수록 면적이 크게 왜곡되므로 정밀 면적 분석에는 적합하지 않습니다.</p>
</details>

**Q4. QuickMapServices 플러그인을 처음 설치했을 때 한국 브이월드(VWorld)나 위성지도가 보이지 않습니다. 이를 활성화하기 위해 Settings에서 눌러야 하는 버튼은?**
1. Clear cache
2. Get contributed pack
3. Reset plugins
4. Export to PDF

<details>
<summary>정답 및 해설 보기</summary>
<p><strong>정답: 2번 (Get contributed pack)</strong><br>
기본 설치 시에는 소수의 배경지도만 보이며, Settings > More services 탭에서 'Get contributed pack'을 클릭해야 전 세계 커뮤니티가 등록한 VWorld, ESRI 위성영상 등이 추가됩니다.</p>
</details>

**Q5. 위경도(`EPSG:4326`) 데이터를 한국 투영좌표계(`EPSG:5179`)로 바꿀 때, 레이어 속성에서 좌표계 이름만 `5179`로 변경했더니 지도가 사라졌습니다. 올바른 해결 방법은?**
1. QGIS를 삭제하고 다시 설치한다.
2. 원래 좌표계(`EPSG:4326`)로 되돌린 뒤, '다른 이름으로 저장' 또는 '레이어 재투영(Reproject Layer)' 도구를 사용해 변환한다.
3. 배경지도를 삭제한다.
4. 컴퓨터의 해상도를 높인다.

<details>
<summary>정답 및 해설 보기</summary>
<p><strong>정답: 2번</strong><br>
좌표계 이름표만 바꾸는 것(Set CRS)은 실제 숫자 값을 변환하지 않습니다. 반드시 원본 좌표계를 유지한 상태에서 '재투영(Reproject)'을 통해 좌표 값을 수학적으로 변환해야 합니다.</p>
</details>

**Q6. 서로 다른 좌표계를 가진 두 레이어가 QGIS 화면에 자동으로 겹쳐 보이는 기능을 무엇이라고 하나요?**
1. OTF (On-The-Fly) 실시간 투영
2. CSV 지오코딩
3. DEM 음영기복
4. GeoPackage 압축

<details>
<summary>정답 및 해설 보기</summary>
<p><strong>정답: 1번 (OTF 실시간 투영)</strong><br>
QGIS는 프로젝트 좌표계에 맞춰 서로 다른 좌표계의 레이어를 화면상에서 임시로 겹쳐 보여줍니다. 단, 실제 공간분석을 수행할 때는 두 레이어의 좌표계를 동일하게 재투영해 통일하는 것이 안전합니다.</p>
</details>
