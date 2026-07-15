# DataPersistence-hyunjunchoi-21008753

반도체 시료 생산주문관리 시스템 - PoC 2: 데이터 영속성 처리

## 목적
파일/JSON/DB 등 선택한 방식으로 데이터를 저장·불러오는 구조(CRUD 포함)를 검증하기 위한 PoC.
애플리케이션을 재실행해도 데이터가 유지되는지 확인합니다.

## 저장 방식
SQLite (`samples.db`, 프로젝트 루트에 자동 생성)

## 구조
```
app/
  db.py          # SQLite 연결 및 스키마 초기화
  models.py      # Sample 데이터 클래스
  repository.py  # SampleRepository: Create/Read/Update/Delete
main.py          # 콘솔 메뉴 진입점
tests/           # in-memory sqlite 기반 CRUD 단위 테스트
```

## 실행 방법
```
python main.py
```
프로그램을 종료 후 다시 실행해도 `samples.db`에 저장된 데이터가 유지됩니다.

## 테스트
```
python -m unittest discover tests
```

## 담당자
- 이름: hyunjunchoi
- 사번: 21008753
