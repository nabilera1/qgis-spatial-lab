# 🌍 QGIS Spatial Lab (초보자를 위한 QGIS 공간정보 실습)

고등학생과 대학생이 **최신 QGIS(3.40 LTR 이상)**와 공공데이터를 활용해 공간 데이터를 분석하고, 웹지도 배포 및 파이썬(PyQGIS) 자동화까지 단계별로 익힐 수 있도록 구성한 실습형 교재입니다.

- 🌐 **온라인 교재 (GitHub Pages):** https://nabilera1.github.io/qgis-spatial-lab/
- 📚 **위키독스 연동:** 모든 마크다운 문서는 GitHub Raw 이미지 URL을 사용하여 위키독스(WikiDocs)에 그대로 동기화할 수 있습니다.

## 📖 전체 커리큘럼 (총 8차시)

| 차시 | 제목 | 핵심 키워드 |
| :---: | :--- | :--- |
| 1차시 | [GIS의 이해와 QGIS 최신 환경 구축](docs/ch01_intro_qgis.md) | 레이어, 벡터 vs 래스터, GeoPackage(`.gpkg`), QGIS LTR |
| 2차시 | [좌표계(CRS)와 배경지도 활용](docs/ch02_crs_basemap.md) | EPSG:4326, EPSG:5179/5186, QuickMapServices, VWorld |
| 3차시 | [공공데이터(CSV)로 나만의 지도 만들기](docs/ch03_public_data_csv.md) | CSV 위경도 로드, UTF-8 인코딩, 속성 테이블, 필터링 |
| 4차시 | [지도 시각화(심볼로지)와 라벨링](docs/ch04_symbology_labeling.md) | 분류값, 단계구분도(Choropleth), 히트맵, 가독성 라벨 |
| 5차시 | [공간분석 기초 (벡터 연산)](docs/ch05_vector_analysis.md) | 버퍼(Buffer), 클립(Clip), 교차(Intersection), 공간 결합 |
| 6차시 | [래스터 데이터와 지형(DEM) 분석](docs/ch06_raster_dem.md) | DEM, 등고선(Contour), 경사도(Slope), 음영기복도(Hillshade) |
| 7차시 | [인쇄 조판과 인터랙티브 웹지도 배포](docs/ch07_layout_webmap.md) | 인쇄 레이아웃 5대 요소, PDF 출력, `qgis2web` 웹지도 |
| 8차시 | [미니 프로젝트 & PyQGIS 파이썬 입문](docs/ch08_project_pyqgis.md) | 입지 분석 프로젝트, QGIS 파이썬 콘솔, `processing.run()` |

## 🚀 GitHub Pages 자동 배포 방법

1. 이 리포지토리의 파일들을 `main` 브랜치에 업로드(Push)합니다.
2. GitHub 상단 탭에서 **Actions** 메뉴를 클릭해 `Deploy MkDocs to GitHub Pages` 워크플로우가 완료(초록색 체크)될 때까지 1~2분 기다립니다.
3. **Settings > Pages**로 이동하여 **Source**를 `Deploy from a branch`, **Branch**를 `gh-pages` (`/root`)로 선택한 뒤 **Save**를 누릅니다.
4. 잠시 후 `https://nabilera1.github.io/qgis-spatial-lab/` 에서 웹 교재가 열립니다.
