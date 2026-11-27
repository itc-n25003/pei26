'''
m2_q5.pyをコピーし、m2_q5_kadai.pyという名前で保存してください。
既存の出力に続けて、「課題:小山田花子の誕生日:10月13日」と表示するコードを追加してください。
'''

names = ['鈴木太郎','田中花子']
print(names[-2]) # ...(25)ア.鈴木太郎

list_a = [12, 9, 13, 3, 7, 10]
list_b = [] # [10, 8, 10, 5, 7, 9]
for i in list_a:
    list_b.append(int(i / 2 + 4))
print(f'私は{list_b[4]}歳です。')   # ...(26)イ.私は7歳です。

month = 0
for i in list_a[-4:-2]:
    month += int(i /2)
day = (list_a[2] + 30) // 2
print(f'{names[1]}の誕生日:{month}月{day}日')   # ...(27)ウ.田中花子の誕生日:7月21日

list_c = [] # [4, 10]
for i in range(0, 12, 2):
    if i % 3 == 2:
        list_c.pop()
    else:
        list_c.append(i)
print(f'{names[-1][-2:]}の誕生日:{list_c[0]}月{list_c[1]}日')    # ...(28)ウ.花子の誕生日:4月10日

names.append(names[1][0:2] + names[0][2:])
names += ['小山田明子','小森鈴太郎']
total = 0
for s in names:
    if s.startswith('田'):
        total += 1
    elif s.find('鈴') > 0:
        total += s.find('鈴')
    elif len(s) > 4:
        total +=len(s)
print(total)    # ...(29)ウ.9
print(f'{names[3][:3]}{names[-1][-2:]}の誕生日:{list_a[-1]}月{list_a[2]}日')
