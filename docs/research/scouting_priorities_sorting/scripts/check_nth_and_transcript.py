from disasm_more import dump_func_details
import json

print("=== Dump Bindings.GetNthProperty (0x014c1450, 600) ===")
dump_func_details("Bindings.GetNthProperty", 0x014c1450, 600)

print("\n=== Dump SpecificallyScoutedPersonReference.GetPropertyInternal ===")
# Let's check RVAs around 0x00696f70..0x00697600
dump_func_details("SpecificallyScoutedPersonReference area", 0x00696bc0, 1000)

print("\n=== Check transcript.jsonl for trace_sorting_and_props or recent steps ===")
t_path = r"C:\Users\mcaka\.gemini\antigravity\brain\f3fe4be7-d8a5-4ec7-895a-ec06f09f2529\.system_generated\logs\transcript.jsonl"
with open(t_path, "r", encoding="utf-8") as f:
    lines = f.readlines()
print(f"Total lines in transcript.jsonl: {len(lines)}")
for idx, line in enumerate(lines[-40:]):
    obj = json.loads(line)
    step = obj.get("step_index")
    stype = obj.get("type")
    content = str(obj.get("content", ""))[:200].replace("\n", " ")
    thinking = str(obj.get("thinking", ""))[:200].replace("\n", " ")
    print(f"  [{step}] {stype}: content={content!r} | thinking={thinking!r}")
