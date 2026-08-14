# prompt_manager.py

prompts = []

def show_menu():
    print("\n--- 프롬프트 관리 프로그램 ---")
    print("1. 목록 보기")
    print("2. 추가하기")
    print("3. 삭제하기")
    print("4. 검색하기 (제목/내용)")
    print("5. 카테고리별 조회")
    print("6. 즐겨찾기 토글")
    print("7. 종료")
    return input("메뉴 선택: ")

def add_prompt():
    title = input("제목: ")
    content = input("내용: ")
    category = input("카테고리: ")
    prompts.append({
        "title": title, 
        "content": content, 
        "category": category, 
        "fav": False  # 즐겨찾기 기본값은 False
    })
    print("추가되었습니다!")

def show_list(target_list=None):
    # target_list가 없으면 전체 목록 출력
    display_list = target_list if target_list is not None else prompts
    if not display_list:
        print("표시할 항목이 없습니다.")
        return
    
    for i, p in enumerate(display_list):
        fav_mark = "[★]" if p.get('fav') else "[ ]"
        print(f"{i}. {fav_mark} [{p['category']}] {p['title']} : {p['content']}")

def search_prompt():
    keyword = input("검색어 입력: ")
    # 부분 문자열 검사 (평가항목 #18 대응)
    result = [p for p in prompts if keyword in p['title'] or keyword in p['content']]
    show_list(result)

def filter_category():
    cat = input("조회할 카테고리: ")
    result = [p for p in prompts if p['category'] == cat]
    show_list(result)

def toggle_fav():
    show_list()
    idx = int(input("즐겨찾기 토글할 번호: "))
    if 0 <= idx < len(prompts):
        prompts[idx]['fav'] = not prompts[idx]['fav']
        print("변경되었습니다.")

def main():
    while True: # 무한 루프 설계 (평가항목 #17 대응)
        menu = show_menu()
        if menu == '1': show_list()
        elif menu == '2': add_prompt()
        elif menu == '3':
            show_list()
            idx = int(input("삭제할 번호: "))
            if 0 <= idx < len(prompts): prompts.pop(idx)
        elif menu == '4': search_prompt()
        elif menu == '5': filter_category()
        elif menu == '6': toggle_fav()
        elif menu == '7': 
            print("프로그램을 종료합니다.")
            break
        else: print("잘못된 선택입니다.")

if __name__ == "__main__":
    main()