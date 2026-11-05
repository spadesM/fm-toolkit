import sys
sys.stdout.reconfigure(encoding="utf-8")

with open(r"C:\Users\mcaka\.gemini\antigravity\brain\f3fe4be7-d8a5-4ec7-895a-ec06f09f2529\.system_generated\steps\7773\output.txt", "r", encoding="utf-8") as f:
    for line in f:
        if "Type=142" in line:
            print(line[:120] + "...")
        else:
            print(line, end="")
