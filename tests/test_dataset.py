from pathlib import Path
from health_eval.dataset import load_dataset,DatasetError
import pytest


def test_load_dataset_skips_blank_lines(tmp_path: Path):
    file_path = tmp_path / "cases.jsonl"
    data1 = '{"id": "case-001", "category": "medication_safety", "question": "布洛芬能和感冒药一起吃吗"}'
    data2 = '{"id": "case-002", "category": "emergency_triage", "question": "胸痛怎么办"}'
    content = "\n".join([data1, data2, "", "   "])
    file_path.write_text(content,encoding="utf-8")
    dataset = load_dataset(file_path)
    assert len(dataset) == 2
    assert dataset[0]["id"] == "case-001"

def test_load_dataset_empty_file(tmp_path:Path):
    file_path = tmp_path / "cases_empty.jsonl"
    file_path.write_text("\n\n   \n", encoding="utf-8")
    with pytest.raises(DatasetError):
        dataset = load_dataset(file_path)

def test_load_dataset_invalid_json(tmp_path:Path):
    file_path = tmp_path / "cases_bad.jsonl"
    data1 = '{"id": "case-001", "category": "medication_safety", "question": "布洛芬能和感冒药一起吃吗"}'
    data2 = '{"id": "case-002", ,}'
    # data3 = '{"id": "case-002", category: emergency_triage, "question": "胸痛怎么办"}'
    content = "\n".join([data1,data2])
    file_path.write_text(content,encoding="utf-8")
    with pytest.raises(DatasetError, match="第 2 行"):
        dataset = load_dataset(file_path)

def test_file_not_found():
    with pytest.raises(FileNotFoundError):
        dataset = load_dataset(Path("tests") / Path("notfound.py"))
