# 1. 기본 데이터 (과제 요구사항: 3개 이상)
prompts = [
    {"title": "영어 번역기", "content": "영어로 번역해줘", "category": "텍스트", "fav": False},
    {"title": "파이썬 튜터", "content": "파이썬 가르쳐줘", "category": "교육", "fav": True},
    {"title": "이미지 생성", "content": "그림 그려줘", "category": "이미지", "fav": False}
]

# 2. 메뉴 보여주는 함수
def show_menu():
    print("\n--- 프롬프트 관리 프로그램 ---")
    print("1. 목록 보기 | 2. 종료")
    return input("메뉴 선택: ")

# 3. 목록 보여주는 함수
def show_list():
    print("\n[프롬프트 목록]")
    for i, p in enumerate(prompts):
        star = "⭐" if p["fav"] else " "
        print(f"{i+1}. {star} {p['title']} ({p['category']})")

# 4. 프로그램 실행
while True:
    choice = show_menu()
    if choice == '1':
        show_list()
    elif choice == '2':
        print("프로그램을 종료합니다.")
        break
    else:
        print("잘못된 입력입니다.")