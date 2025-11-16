import sys, json
data = json.load(open(sys.argv[1])) if len(sys.argv)>1 else json.load(sys.stdin)
print(json.dumps(data, indent=2, ensure_ascii=False))
