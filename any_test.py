
students = {
    "张三": {
        "age": 20,
        "score": 85,
        "city": "北京"
    },
    "李四": {
        "age": 19,
        "score": 92,
        "city": "上海"
    },
    "王五": {
        "age": 21,
        "score": 78,
        "city": "广州"
    }
}

for info in students.values():
    print(f"学生姓名：{info['age']}")

