# 이 부분이 반드시 맨 위에 있어야 합니다!
prompts = [
    {"title": "영어 번역기", "content": "영어로 번역해줘", "category": "텍스트", "fav": False},
    {"title": "파이썬 튜터", "content": "파이썬 가르쳐줘", "category": "교육", "fav": True},
    {"title": "이미지 생성", "content": "그림 그려줘", "category": "이미지", "fav": False}
]

# ... 그 아래에 def add_prompt(): 등의 함수들이 와야 합니다.

# ... (기존 prompts 리스트와 show_list 함수는 그대로 두세요)

def show_list():
    print("\n--- 프롬프트 목록 ---")
    for i, p in enumerate(prompts):
        status = "[★]" if p['fav'] else "[ ]"
        print(f"{i+1}. {status} {p['title']} ({p['category']})")

def add_prompt():
    print("\n--- 새 프롬프트 추가 ---")
    title = input("제목을 입력하세요: ")
    content = input("내용을 입력하세요: ")
    category = input("카테고리를 입력하세요: ")
    
    if title and content and category: # 비어있지 않은지 확인
        new_p = {"title": title, "content": content, "category": category, "fav": False}
        prompts.append(new_p)
        print("성공적으로 추가되었습니다!")
    else:
        print("모든 항목을 입력해야 합니다.")

def show_menu():
    print("\n--- 프롬프트 관리 프로그램 ---")
    print("1. 목록 보기 | 2. 추가하기 | 3. 종료") # 2번 추가!
    return input("메뉴 선택: ")

# 실행 루프 수정
while True:
    choice = show_menu()
    if choice == '1':
        show_list()
    elif choice == '2': # 추가하기 기능 연결
        add_prompt()
    elif choice == '3': # 종료 번호 변경
        print("프로그램을 종료합니다.")
        break
    else:
        print("잘못된 입력입니다.")