import json

t_path = r"C:\Users\mcaka\.gemini\antigravity\brain\f3fe4be7-d8a5-4ec7-895a-ec06f09f2529\.system_generated\logs\transcript.jsonl"
with open(t_path, "r", encoding="utf-8") as f:
    for line in f:
        if any(k in line for k in ["trace_sorting_and_props", "J1Ct", "SpecificallyScoutedPersonReference", "ScoutPlayerPrioritiesReference", "015aa320", "015f0040"]):
            obj = json.loads(line)
            step = obj.get("step_index")
            stype = obj.get("type")
            content = str(obj.get("content", ""))[:400].replace("\n", " ")
            thinking = str(obj.get("thinking", ""))[:400].replace("\n", " ")
            tcalls = [tc.get("name") + ":" + str(tc.get("args", ""))[:150] for tc in obj.get("tool_calls", [])]
            print(f"[{step}] {stype} calls={tcalls}\n  thinking={thinking}\n  content={content}\n")
