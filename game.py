import random

def main():
    answer = random.randint(1, 100)
    attempts = 0

    print("=== 数字当てゲーム ===")
    print("1から100の数字を当ててください！")
    print()

    while True:
        try:
            guess = int(input("数字を入力してください: "))
        except ValueError:
            print("整数を入力してください。\n")
            continue

        if guess < 1 or guess > 100:
            print("1から100の範囲で入力してください。\n")
            continue

        attempts += 1

        if guess < answer:
            print("もっと大きい数字です。\n")
        elif guess > answer:
            print("もっと小さい数字です。\n")
        else:
            print(f"正解！ 答えは {answer} でした！")
            print(f"{attempts} 回で当てました！")
            break

if __name__ == "__main__":
    main()
