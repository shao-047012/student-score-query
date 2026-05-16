import json


with open("students.json", "r", encoding="utf-8") as f:
    data = json.load(f)

def report(student):
    """計算並回傳該學生的成績報告"""
    scores = student["scores"]
    total = sum(scores)
    highest = max(scores)
    lowest = min(scores)
    avg = total / len(scores)
    return {"total": total, "highest": highest, "lowest": lowest, "avg": avg}

while True:
    name = input("請輸入學生姓名 (或輸入 q 離開)：").strip()

    if name.lower() == "q":
        print("已退出查詢系統！")
        break

    found = None
    for student in data:
        if student["name"].lower() == name.lower():
            found = student
            break

    if found:
        result = report(found)
        print(f"{found['name']} 的成績：")
        print(f"  總分：{result['total']}")
        print(f"  平均：{result['avg']:.1f}")
    else:
        print(f"找不到 {name} 的資料，請重新輸入！")
        continue  
        
        