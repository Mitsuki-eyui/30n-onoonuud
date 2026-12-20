import json

data = {"хоол": "бууз"}
print(json.dumps(data))
print(json.dumps(data, ensure_ascii=False))
