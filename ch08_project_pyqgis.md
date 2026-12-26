# 8차시. 미니 프로젝트 & PyQGIS 파이썬 자동화 입문

## 🎯 학습 목표
1. 지금까지 배운 1~7차시 기술을 총동원해 **'우리 동네 공공시설 접근성·입지 분석' 미니 프로젝트**를 기획하고 수행할 수 있다.
2. GUI 수동 작업의 한계를 이해하고, **QGIS 파이썬 콘솔(PyQGIS)**로 레이어 조회 및 버퍼 분석을 자동화할 수 있다.
3. 파이썬 데이터 분석 생태계(`GeoPandas`, `Folium`)와 QGIS를 연계하는 확장 방향을 파악한다.

---

## 1. 실전 미니 프로젝트: 우리 동네 최적 입지 찾기

고등학생 수행평가·탐구보고서나 대학생 팀 프로젝트로 바로 활용할 수 있는 주제 예시입니다.

### 추천 프로젝트 주제 3선
1. **청소년 스터디·도서관 사각지대 분석:** 학교 위치(점)와 공공도서관 500m 버퍼를 비교해, 도서관 접근성이 떨어지는 학교 주변(차집합)에 신규 작은도서관 후보지 제안
2. **우리 동네 폭염 쉼터·그늘막 최적 입지 선정:** 유동인구/버스정류장 밀집도(히트맵)와 기존 공원 분포를 겹쳐 녹지 부족 지역 도출
3. **등산로·산책로 경사도 안전 지도 제작:** DEM 경사도 분석(6차시)과 실제 등산로 데이터를 결합해 초보자용 완만 코스 vs 급경사 주의 구간 시각화

### 프로젝트 수행 5단계 체크리스트
- [ ] **1단계 (질문 정의):** 해결하고 싶은 공간 문제와 분석 기준(예: 반경 500m, 경사도 15° 이하) 설정
- [ ] **2단계 (데이터 수집):** 공공데이터포털(data.go.kr), 브이월드, 국토정보플랫폼에서 CSV·GeoJSON·DEM 수집
- [ ] **3단계 (전처리 & 좌표계 통일):** GeoPackage(`.gpkg`)로 저장 및 `EPSG:5179` 재투영
- [ ] **4단계 (공간분석 & 시각화):** 버퍼·클립·교차·차집합 연산 수행 후 단계구분도/분류값 스타일링
- [ ] **5단계 (결과 공유):** 인쇄 조판 PDF 지도 + `qgis2web` 웹지도 제작 후 GitHub Pages에 포트폴리오 게시

---

## 2. 한 걸음 더: 왜 PyQGIS(파이썬)를 배울까?

데이터가 1~2개일 때는 마우스로 클릭하는 것이 빠릅니다. 하지만 전국 226개 시군구 파일을 하나씩 열어 재투영하고 500m 버퍼를 만들어야 한다면 어떨까요? 마우스로 하면 몇 시간이 걸리지만, **PyQGIS(파이썬 스크립트)**를 쓰면 단 10초 만에 끝납니다.

![GUI 수동 작업 vs PyQGIS 자동화 비교](https://raw.githubusercontent.com/nabilera1/qgis-spatial-lab/main/docs/images/ch08_pyqgis_workflow.png)

---

## 3. 따라하기 실습: QGIS 파이썬 콘솔 첫 실행

### Step 1. 파이썬 콘솔 열기
1. `public_facilities` 레이어가 열려 있는 상태에서 상단 메뉴 `[플러그인] → [파이썬 콘솔]` (단축키 `Ctrl + Alt + P`)을 누릅니다.
2. 콘솔 창 상단의 **편집기 보이기(메모장 아이콘)**를 클릭해 코드 편집기를 엽니다.

### Step 2. 자동 재투영 + 500m 버퍼 스크립트 실행
아래 코드를 복사해 편집기에 붙여넣고 **스크립트 실행(초록색 재생 버튼)**을 눌러보세요! ([스크립트 파일 다운로드](https://raw.githubusercontent.com/nabilera1/qgis-spatial-lab/main/docs/data/pyqgis_sample_script.py))

```python
from qgis.core import QgsProject
import processing

# 1. 현재 프로젝트의 모든 레이어 이름과 좌표계 출력
project = QgsProject.instance()
for layer in project.mapLayers().values():
    print(f"- {layer.name()} | CRS: {layer.crs().authid()}")

# 2. 레이어 패널에서 현재 클릭된(활성화된) 레이어 가져오기
active_layer = iface.activeLayer()

if active_layer:
    # 3. EPSG:5179로 재투영 후 500m 버퍼 자동 생성
    reproj = processing.run("native:reprojectlayer", {
        'INPUT': active_layer,
        'TARGET_CRS': 'EPSG:5179',
        'OUTPUT': 'memory:reprojected_5179'
    })['OUTPUT']

    buf = processing.run("native:buffer", {
        'INPUT': reproj,
        'DISTANCE': 500,
        'SEGMENTS': 16,
        'DISSOLVE': False,
        'OUTPUT': 'memory:auto_buffer_500m'
    })['OUTPUT']

    project.addMapLayer(buf)
    print("완료: 500m 버퍼 레이어가 자동으로 추가되었습니다!")
```

> **실무 꿀팁:** `processing.run("native:buffer", ...)` 같은 알고리즘 이름과 파라미터가 헷갈릴 때는, QGIS GUI에서 한 번 실행한 뒤 `[공간 처리] → [이력(History)]` 창을 열어보세요! 방금 마우스로 클릭해 실행한 작업의 **정확한 파이썬 코드가 자동으로 기록**되어 있어 그대로 복사해 쓸 수 있습니다.

---

## 📝 8차시 핵심 확인 퀴즈 (6문항)

**Q1. QGIS 내부에서 반복적인 공간분석 작업을 파이썬 코드로 자동화할 수 있게 해주는 API 및 콘솔 환경을 무엇이라고 하나요?**
1. PyQGIS
2. HTML5
3. QuickMapServices
4. GeoPackage

<details>
<summary>정답 및 해설 보기</summary>
<p><strong>정답: 1번 (PyQGIS)</strong><br>
QGIS는 파이썬 인터프리터를 기본 내장하고 있어, PyQGIS API를 통해 레이어 로딩, 공간분석, 스타일링, 지도 내보내기까지 모든 기능을 코드로 자동화할 수 있습니다.</p>
</details>

**Q2. PyQGIS 코드에서 QGIS 공간처리 툴박스(버퍼, 클립, 재투영 등)의 알고리즘을 실행할 때 호출하는 핵심 함수는?**
1. `print()`
2. `processing.run()`
3. `qgis.delete()`
4. `input()`

<details>
<summary>정답 및 해설 보기</summary>
<p><strong>정답: 2번 (processing.run())</strong><br>
`processing.run("알고리즘ID", {파라미터 딕셔너리})` 형태로 QGIS에 내장된 수백 개의 공간분석 도구를 파이썬에서 바로 실행할 수 있습니다.</p>
</details>

**Q3. PyQGIS 코드에서 출력 경로를 `'OUTPUT': 'memory:auto_buffer'`처럼 `memory:`로 지정하면 어떤 특징이 있나요?**
1. 하드디스크에 영구 파일로 저장되지 않고, 임시 메모리 레이어로 빠르게 생성되어 테스트·중간 과정에 유리하다.
2. 컴퓨터 전원이 꺼져도 영구적으로 남는다.
3. 자동으로 GitHub에 업로드된다.
4. 파일 크기가 10GB로 고정된다.

<details>
<summary>정답 및 해설 보기</summary>
<p><strong>정답: 1번</strong><br>
중간 분석 단계마다 불필요한 파일을 디스크에 쌓지 않으려면 `memory:` 임시 레이어를 활용하고, 최종 결과물만 `.gpkg` 파일 경로로 저장하는 것이 깔끔합니다.</p>
</details>

**Q4. 마우스로 방금 실행한 버퍼나 클립 도구의 정확한 PyQGIS 파이썬 명령어를 쉽게 확인하고 복사할 수 있는 QGIS 메뉴는?**
1. 프로젝트 속성
2. 공간 처리 → 이력 (Processing History)
3. 인쇄 레이아웃
4. 플러그인 삭제

<details>
<summary>정답 및 해설 보기</summary>
<p><strong>정답: 2번 (공간 처리 → 이력)</strong><br>
공간 처리 이력 창에는 사용자가 GUI로 실행한 모든 알고리즘과 파라미터가 파이썬 코드 형태로 자동 기록되어 있어 초보자가 PyQGIS를 익히는 최고의 선생님 역할을 합니다.</p>
</details>

**Q5. '공공도서관 접근성 사각지대'를 찾는 미니 프로젝트를 진행할 때, 가장 논리적인 공간분석 흐름은?**
1. 인쇄 조판 → CSV 수집 → 좌표계 삭제
2. 데이터 수집(학교·도서관) → `EPSG:5179` 재투영 → 도서관 500m 버퍼 생성 → 버퍼 밖에 있는 학교 필터링 → 시각화 및 웹지도 배포
3. 음영기복도 생성 → 라벨 삭제 → 종료
4. 배경지도만 켜고 스크린샷 저장

<details>
<summary>정답 및 해설 보기</summary>
<p><strong>정답: 2번</strong><br>
데이터 수집 → 좌표계 통일(재투영) → 공간 연산(버퍼·차집합/필터링) → 시각화·배포의 순서가 GIS 분석의 정석 파이프라인입니다.</p>
</details>

**Q6. [OX 퀴즈] QGIS 밖의 주피터 노트북(Jupyter Notebook)이나 파이썬 환경에서도 `GeoPandas` 라이브러리를 사용하면 QGIS에서 만든 GeoPackage(`.gpkg`) 파일을 그대로 불러와 데이터 분석을 이어갈 수 있다.**
1. O (맞다)
2. X (틀리다)

<details>
<summary>정답 및 해설 보기</summary>
<p><strong>정답: 1번 (O)</strong><br>
GeoPackage(`.gpkg`)는 개방형 국제 표준이므로 QGIS와 파이썬 `GeoPandas`(`gpd.read_file("파일.gpkg")`) 사이에서 데이터 손실 없이 완벽하게 호환됩니다.</p>
</details>
