import random
secret = random.randint(1, 100)
attempts=1
guess=int(input("Nhập số bạn đoán :"))
while guess!=secret:
    if(guess<secret):
        print("chọn số lớn hơn ",guess)
    elif(guess>secret):
        print("chọn số nhỏ hơn",guess)
    guess=int(input("Nhập số bạn đoán :"))
    attempts+=1
print("Bạn đã đoán đúng số",secret,"sau",attempts,"lần đoán")