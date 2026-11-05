with open(r'C:\Users\mcaka\.gemini\antigravity\brain\f3fe4be7-d8a5-4ec7-895a-ec06f09f2529\.system_generated\steps\1323\output.txt', encoding='utf-8') as f:
    lines = f.readlines()

for line in lines:
    if line.startswith('===') or '  --- Table' in line or 'Binding:' in line or 'DisableSorting:' in line or 'Reorderable:' in line or 'FactoryAsset:' in line or 'InitFunction:' in line or 'SortedColumn:' in line:
        print(line.rstrip())
