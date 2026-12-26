# 📚 GitHub Pages & 위키독스(WikiDocs) 동시 운영 가이드

이 교재(`qgis-spatial-lab`)는 **GitHub Pages(MkDocs Material)**와 **위키독스(WikiDocs)** 양쪽에서 동시에 깔끔하게 보이도록 설계되었습니다.

## 1. GitHub에 업로드 후 자동 웹사이트 배포하기

1. 내려받은 `qgis-spatial-lab.zip` 압축을 풉니다.
2. `https://github.com/nabilera1/qgis-spatial-lab` 리포지토리의 **`main`** 브랜치에 모든 파일(`docs/`, `.github/`, `mkdocs.yml`, `requirements.txt`, `README.md`)을 업로드(또는 Git Push)합니다.
   - *참고:* GitHub 웹 화면에서 드래그 업로드할 때는 숨김 폴더(`.github`)가 누락될 수 있으므로, **VS Code / Cursor AI / PyCharm / Git Bash**에서 `git push`로 올리는 것을 권장합니다.
3. 업로드 후 리포지토리 상단 **Actions** 탭에서 `Deploy MkDocs to GitHub Pages` 워크플로우가 초록색 체크로 완료될 때까지 약 1분 기다립니다.
4. **Settings → Pages** 메뉴에서:
   - **Source:** `Deploy from a branch`
   - **Branch:** `gh-pages` / `/ (root)` 선택 후 **Save** 클릭.
5. 1~2분 뒤 `https://nabilera1.github.io/qgis-spatial-lab/` 주소로 접속하면 완성된 온라인 교재가 열립니다!

## 2. 위키독스(WikiDocs) 연동 방법

이 교재의 모든 마크다운 파일(`docs/ch01_*.md` ~ `docs/ch08_*.md`)에는 이미지 주소가 상대 경로가 아닌 **GitHub Raw URL**로 작성되어 있습니다.

```markdown
![GIS 레이어 개념도](https://raw.githubusercontent.com/nabilera1/qgis-spatial-lab/main/docs/images/ch01_gis_layers.png)
```

덕분에 다음과 같은 장점이 있습니다.
* **이미지 깨짐 방지:** GitHub `main` 브랜치에 파일이 올라가 있기만 하면, 위키독스 편집기에 마크다운 본문을 그대로 붙여넣거나 GitHub 연동 기능을 써도 모든 다이어그램 이미지와 실습 데이터 다운로드 링크가 즉시 작동합니다.
* **단일 소스 관리 (Single Source of Truth):** 오타를 고치거나 새 차시를 추가할 때 GitHub의 마크다운 파일만 수정하면 GitHub Pages는 자동 반영되고, 위키독스에서도 쉽게 동기화할 수 있습니다.
* **퀴즈 접기/펼치기 호환:** 각 차시의 퀴즈 해설은 표준 HTML `<details><summary>` 태그로 작성되어 GitHub, MkDocs, 위키독스 모두에서 깔끔하게 접고 펼칠 수 있습니다.

## 3. 향후 교재 확장 팁
* 새로운 9차시(`docs/ch09_geopandas.md`)를 추가하려면 `docs/` 폴더에 마크다운 파일을 만들고, `mkdocs.yml`의 `nav:` 목록에 한 줄만 추가한 뒤 Push하면 웹사이트 메뉴에 자동 반영됩니다.
