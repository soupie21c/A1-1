# 1. 프롬프트 저장 리스트
prompts = ["너는 친절한 AI 튜터야.", "파이썬 코드를 리뷰해줘."]

# 2. 현재 목록 보기
print("--- 나의 프롬프트 목록 ---")
for i, p in enumerate(prompts, 1):
    print(f"{i}. {p}")

# 3. 새로운 프롬프트 추가 기능
new_prompt = input("\n새로운 프롬프트를 입력하세요: ")
prompts.append(new_prompt)

# 4. 프롬프트 삭제 기능
delete_num = int(input("\n삭제할 프롬프트 번호를 입력하세요: "))
if 0 < delete_num <= len(prompts):
    removed = prompts.pop(delete_num - 1)
    print(f"'{removed}' 프롬프트가 삭제되었습니다.")
else:
    print("잘못된 번호입니다.")

# 5. 최종 목록 확인
print("\n--- 최종 프롬프트 목록 ---")
for i, p in enumerate(prompts, 1):
    print(f"{i}. {p}")