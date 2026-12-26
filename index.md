# 🌍 QGIS Spatial Lab에 오신 것을 환영합니다

**QGIS Spatial Lab**은 공간정보(GIS)를 처음 접하는 **고등학생과 대학생**을 위해 설계된 단계별 실습 교재입니다.
복잡한 이론을 암기하기보다 **우리 주변의 공공데이터를 직접 지도에 올리고, 분석하고, 웹으로 공유하는 과정**을 통해 공간적 사고력(Spatial Thinking)을 기릅니다.

## 🎯 이 교재를 통해 배우는 것

* **최신 실무 표준 반영:** 구형 Shapefile(`.shp`) 대신 단일 파일 표준인 **GeoPackage(`.gpkg`)**와 최신 **QGIS 3.40 LTR** 환경을 기준으로 학습합니다.
* **초보자 맞춤형 시각 자료:** 좌표계, 벡터·래스터, 공간 연산, 지형 분석 등 추상적인 개념을 한눈에 이해할 수 있는 도식을 차시마다 제공합니다.
* **매 차시 핵심 확인 퀴즈:** 각 차시 마지막에 **6문항의 핵심 퀴즈와 친절한 해설**을 수록해 배운 내용을 스스로 점검할 수 있습니다.
* **실습 샘플 데이터 포함:** `docs/data/` 폴더에 바로 열어볼 수 있는 CSV·GeoJSON·PyQGIS 스크립트가 준비되어 있습니다.

## 🗺️ 8차시 학습 로드맵

| 차시 | 학습 주제 | 주요 실습 결과물 |
| :---: | :--- | :--- |
| **1차시** | [GIS의 이해와 QGIS 최신 환경 구축](ch01_intro_qgis.md) | QGIS LTR 설치 및 첫 프로젝트(`.qgz`) 생성 |
| **2차시** | [좌표계(CRS)와 배경지도 활용](ch02_crs_basemap.md) | VWorld·OSM 배경지도 연동 및 좌표계 변환 |
| **3차시** | [공공데이터(CSV)로 나만의 지도 만들기](ch03_public_data_csv.md) | 김해시 공공시설 CSV 포인트 지도 및 GeoPackage 저장 |
| **4차시** | [지도 시각화(심볼로지)와 라벨링](ch04_symbology_labeling.md) | 시설 유형별 지도, 전국 도시 단계구분도, 히트맵 |
| **5차시** | [공간분석 기초 (벡터 연산)](ch05_vector_analysis.md) | 도보 10분권(500m) 버퍼 및 생활권별 시설 수 집계 |
| **6차시** | [래스터 데이터와 지형(DEM) 분석](ch06_raster_dem.md) | 등고선, 경사도, 3D 느낌의 음영기복도 생성 |
| **7차시** | [인쇄 조판과 인터랙티브 웹지도 배포](ch07_layout_webmap.md) | 보고서용 고해상도 PDF 지도 & 웹 브라우저용 인터랙티브 지도 |
| **8차시** | [미니 프로젝트 & PyQGIS 파이썬 입문](ch08_project_pyqgis.md) | 우리 동네 입지 분석 보고서 & 파이썬 자동 버퍼 스크립트 |

## 📦 실습 데이터 다운로드

아래 링크를 우클릭해 **'다른 이름으로 링크 저장'**하여 내 컴퓨터의 `C:\QGIS_Lab` (영문 경로 권장) 폴더에 저장해 두세요.

* [gimhae_public_facilities.csv (김해시 공공시설 샘플 15곳)](https://raw.githubusercontent.com/nabilera1/qgis-spatial-lab/main/docs/data/gimhae_public_facilities.csv)
* [korea_major_cities.csv (대한민국 주요 12개 도시 인구·면적)](https://raw.githubusercontent.com/nabilera1/qgis-spatial-lab/main/docs/data/korea_major_cities.csv)
* [gimhae_study_area.geojson (생활권 분석용 폴리곤 구역)](https://raw.githubusercontent.com/nabilera1/qgis-spatial-lab/main/docs/data/gimhae_study_area.geojson)
* [pyqgis_sample_script.py (8차시 파이썬 자동화 스크립트)](https://raw.githubusercontent.com/nabilera1/qgis-spatial-lab/main/docs/data/pyqgis_sample_script.py)

!!! tip "실습 폴더 이름 주의사항"
    GIS 프로그램은 폴더 경로에 한글이나 띄어쓰기가 들어가면 일부 플러그인에서 오류가 날 수 있습니다. 실습 폴더는 `C:\QGIS_Lab` 또는 `D:\QGIS_Lab`처럼 **영문과 숫자만** 사용하는 습관을 들이는 것이 좋습니다.
