# 프롬프트 저장 리스트
prompts = ["너는 친절한 AI 튜터야.", "파이썬 코드를 리뷰해줘."]

print("--- 나의 프롬프트 목록 ---")
for i, p in enumerate(prompts, 1):
    print(f"{i}. {p}")

# 새로운 프롬프트 추가 기능
new_prompt = input("\n새로운 프롬프트를 입력하세요: ")
prompts.append(new_prompt)

print("\n--- 업데이트된 목록 ---")
for i, p in enumerate(prompts, 1):
    print(f"{i}. {p}")