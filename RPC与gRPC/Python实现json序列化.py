# ① 序列化：Python 对象 → JSON 字符串
import json

user = {
    "name": "张三",
    "age": 28,
    "tags": ["网络工程师", "Python"]
}

json_str = json.dumps(user, ensure_ascii=False)
print(json_str)
# 输出: {"name": "张三", "age": 28, "tags": ["网络工程师", "Python"]}
print(type(json_str))
# 输出: <class 'str'>  ← 已经变成字符串了！

# ② 反序列化：JSON 字符串 → Python 对象
restored = json.loads(json_str)
print(restored["name"])   # 张三
print(type(restored))     # <class 'dict'>  ← 又变回字典了

# 写入文件（持久化场景）
with open("user.json", "w", encoding="utf-8") as f:
    json.dump(user, f, ensure_ascii=False)

# 从文件读取（反序列化）
with open("user.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)