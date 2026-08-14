
# 1. 초기 프롬프트 리스트
prompts = ["너는 친절한 AI 튜터야.", "파이썬 코드를 리뷰해줘."]

while True:
    print("\n--- ✨ 프롬프트 관리 매니저 ---")
    print("1. 목록 보기")
    print("2. 추가하기")
    print("3. 삭제하기")
    print("4. 종료하기")
    
    choice = input("\n원하는 서비스 번호를 선택하세요: ")

    if choice == "1":
        print("\n--- 나의 프롬프트 목록 ---")
        for i, p in enumerate(prompts, 1):
            print(f"{i}. {p}")

    elif choice == "2":
        new_prompt = input("\n추가할 프롬프트를 입력하세요: ")
        prompts.append(new_prompt)
        print("✅ 추가되었습니다!")

    elif choice == "3":
        # 목록을 먼저 보여주면 사용자가 번호 고르기 편해요!
        print("\n--- 현재 목록 ---")
        for i, p in enumerate(prompts, 1):
            print(f"{i}. {p}")
            
        try:
            delete_num = int(input("\n삭제할 번호를 입력하세요: "))
            if 0 < delete_num <= len(prompts):
                removed = prompts.pop(delete_num - 1)
                print(f"🗑️ '{removed}' 삭제 완료!")
            else:
                print("❌ 잘못된 번호입니다.")
        except ValueError:
            print("❌ 숫자만 입력해주세요!")

    elif choice == "4":
        print("👋 프로그램을 종료합니다. 다음에 또 봐요!")
        break

    else:
        print("⚠️ 1~4번 사이의 숫자만 입력해주세요.")
