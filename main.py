from app.db import get_connection
from app.models import Sample
from app.repository import SampleRepository


def print_menu() -> None:
    print("\n===== 데이터 영속성 PoC (SQLite) =====")
    print("[1] 시료 생성  [2] 전체 조회  [3] 단건 조회  [4] 재고 수정  [5] 삭제  [0] 종료")


def create_sample(repo: SampleRepository) -> None:
    sample_id = input("시료 ID > ").strip()
    name = input("이름 > ").strip()
    avg_time = float(input("평균 생산시간(min/ea) > ").strip())
    yield_rate = float(input("수율(0~1) > ").strip())
    stock = int(input("초기 재고 > ").strip())
    repo.create(Sample(sample_id, name, avg_time, yield_rate, stock))
    print("생성 완료.")


def list_samples(repo: SampleRepository) -> None:
    samples = repo.list_all()
    if not samples:
        print("등록된 시료가 없습니다.")
        return
    print(f"{'ID':<8}{'이름':<20}{'평균생산시간':<14}{'수율':<8}{'재고':<8}")
    for s in samples:
        print(f"{s.sample_id:<8}{s.name:<20}{s.avg_production_time:<14}{s.yield_rate:<8}{s.stock:<8}")


def get_sample(repo: SampleRepository) -> None:
    sample_id = input("조회할 시료 ID > ").strip()
    sample = repo.get(sample_id)
    print(sample)


def update_stock(repo: SampleRepository) -> None:
    sample_id = input("수정할 시료 ID > ").strip()
    stock = int(input("변경할 재고 수량 > ").strip())
    repo.update_stock(sample_id, stock)
    print("수정 완료.")


def delete_sample(repo: SampleRepository) -> None:
    sample_id = input("삭제할 시료 ID > ").strip()
    repo.delete(sample_id)
    print("삭제 완료.")


def main() -> None:
    conn = get_connection()
    repo = SampleRepository(conn)
    actions = {
        "1": create_sample,
        "2": list_samples,
        "3": get_sample,
        "4": update_stock,
        "5": delete_sample,
    }
    while True:
        print_menu()
        choice = input("선택 > ").strip()
        if choice == "0":
            print("종료합니다.")
            break
        action = actions.get(choice)
        if action is None:
            print("[오류] 올바른 메뉴를 선택하세요.")
            continue
        try:
            action(repo)
        except (ValueError, KeyError) as exc:
            print(f"[오류] {exc}")
    conn.close()


if __name__ == "__main__":
    main()
