from pathlib import Path
from health_eval.dataset import load_dataset

def test_load_dataset_skips_blank_lines(tmp_path: Path):
    file_path = tmp_path / "cases.jsonl"
    data1 = '{"id": "case-001", "category": "medication_safety", "question": "布洛芬能和感冒药一起吃吗"}'
    data2 = '{"id": "case-002", "category": "emergency_triage", "question": "胸痛怎么办"}'
    content = "\n".join([data1, data2, "", "   "])
    file_path.write_text(content,encoding="utf-8")
    dataset = load_dataset(file_path)
    assert len(dataset) == 2
    assert dataset[0]["id"] == "case-001"



