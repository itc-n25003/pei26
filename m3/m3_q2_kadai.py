"""
mathモジュールの定数(フィールド)piを利用して出力例のように出力するフォーマット指定を作ってください。
コードの作成・実行ができたらPUSHしたURLをClassroomに提出してください。

【出力例】
3.14
314%
---3
0011
3---
"""

from math import pi

print(f"{pi:.2f}")
print(f"{pi:.0%}")
print(f"{int(pi):->4}")
print(f"{int(pi):0>4b}")
print(f"{int(pi):-<4}")
