# ============================================================
# [8차시 실습] QGIS 파이썬 콘솔(PyQGIS) 기초 자동화 스크립트
# 실행 방법: QGIS 상단 메뉴 [플러그인] -> [파이썬 콘솔] -> 편집기 열기 후 실행
# ============================================================
from qgis.core import QgsProject
import processing

# 1. 현재 프로젝트에 열려 있는 모든 레이어 목록 출력하기
project = QgsProject.instance()
layers = project.mapLayers().values()

print("=== 현재 불러온 레이어 목록 ===")
for layer in layers:
    print(f"- 레이어 이름: {layer.name()} | 좌표계: {layer.crs().authid()}")

# 2. 현재 선택된(활성화된) 벡터 레이어 가져오기
active_layer = iface.activeLayer()

if active_layer is None:
    print("안내: 레이어 패널에서 벡터 레이어를 하나 클릭한 뒤 다시 실행해 주세요.")
else:
    print(f"\n[선택된 레이어] {active_layer.name()} (피처 수: {active_layer.featureCount()}개)")

    # 3. 미터(m) 단위 투영좌표계(EPSG:5179)로 재투영 후 500m 버퍼 자동 생성
    reprojected = processing.run("native:reprojectlayer", {
        'INPUT': active_layer,
        'TARGET_CRS': 'EPSG:5179',
        'OUTPUT': 'memory:reprojected_5179'
    })['OUTPUT']

    buffered = processing.run("native:buffer", {
        'INPUT': reprojected,
        'DISTANCE': 500,        # 반경 500m
        'SEGMENTS': 16,
        'DISSOLVE': False,
        'OUTPUT': 'memory:auto_buffer_500m'
    })['OUTPUT']

    # 4. 결과 레이어를 QGIS 지도에 추가
    project.addMapLayer(buffered)
    print("완료: 500m 버퍼 레이어(auto_buffer_500m)가 자동으로 생성되었습니다!")
