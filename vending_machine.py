class VendingMachine:
    def __init__(self):
        # 1. 사진 속 데이터를 기반으로 리스트 생성 (이름, 가격, 재고)
        self.drinks = [
            {"name": "아이시스 8.0", "price": 800, "stock": 10},
            {"name": "칠성사이다", "price": 1300, "stock": 5},
            {"name": "펩시 제로", "price": 1100, "stock": 8},
            {"name": "칸타타", "price": 2200, "stock": 3},
            {"name": "옥수수수염차", "price": 1600, "stock": 7},
            {"name": "트레비", "price": 1300, "stock": 6},
            {"name": "밀키스", "price": 1100, "stock": 4},
            {"name": "레쓰비", "price": 900, "stock": 12}
        ]
        self.inserted_money = 0
        self.total_profit = 0

    def display_menu(self):
        print("\n--- 자판기 메뉴 ---")
        for i, drink in enumerate(self.drinks):
            status = "재고 있음" if drink['stock'] > 0 else "품절"
            print(f"{i+1}. {drink['name']} - {drink['price']}원 ({status})")
        print("------------------")

    def run_customer_mode(self):
        print("\n[소비자 모드]")
        try:
            # 1000원, 500원, 100원, 50원 단위만 받는다고 가정
            money = int(input("돈을 투입하세요 (단위: 1000, 500, 100, 50): "))
            if money % 50 != 0:
                print("사용 불가능한 단위의 동전/지폐입니다.")
                return
            self.inserted_money += money
            
            while True:
                self.display_menu()
                print(f"현재 투입 금액: {self.inserted_money}원")
                choice = input("구매할 음료 번호를 선택하세요 (종료: q): ")
                
                if choice.lower() == 'q':
                    self.return_change()
                    break
                
                idx = int(choice) - 1
                if 0 <= idx < len(self.drinks):
                    drink = self.drinks[idx]
                    if drink['stock'] <= 0:
                        print("죄송합니다. 재고가 없습니다.")
                    elif self.inserted_money < drink['price']:
                        print("잔액이 부족합니다.")
                    else:
                        drink['stock'] -= 1
                        self.inserted_money -= drink['price']
                        self.total_profit += drink['price']
                        print(f"{drink['name']}가 나왔습니다. (남은 금액: {self.inserted_money}원)")
                else:
                    print("잘못된 번호입니다.")
        except ValueError:
            print("숫자만 입력해주세요.")

    def return_change(self):
        print(f"\n거스름돈 {self.inserted_money}원을 반환합니다.")
        change = self.inserted_money
        coins = [500, 100, 50]
        result = {}
        
        for coin in coins:
            count = change // coin
            result[coin] = count
            change %= coin
            
        print("거스름돈 구성:")
        for coin, count in result.items():
            print(f"- {coin}원: {count}개")
        
        self.inserted_money = 0

    def run_admin_mode(self):
        print("\n[관리자 모드]")
        pw = input("비밀번호를 입력하세요: ")
        if pw == "1234":  # 임의 비밀번호
            print(f"총 누적 수익: {self.total_profit}원")
            print("재고 현황:")
            for drink in self.drinks:
                print(f"- {drink['name']}: {drink['stock']}개")
            
            # 재고 채우기 기능
            if input("\n재고를 모두 채우시겠습니까? (y/n): ") == 'y':
                for drink in self.drinks:
                    drink['stock'] = 10
                print("모든 재고가 보충되었습니다.")
        else:
            print("비밀번호가 틀렸습니다.")

# 메인 실행 루프
vm = VendingMachine()
while True:
    print("\n[자판기 시스템]")
    print("1. 소비자 모드")
    print("2. 관리자 모드")
    print("3. 종료")
    mode = input("메뉴를 선택하세요: ")
    
    if mode == '1':
        vm.run_customer_mode()
    elif mode == '2':
        vm.run_admin_mode()
    elif mode == '3':
        print("프로그램을 종료합니다.")
        break
    else:1
        print("다시 선택해주세요.")