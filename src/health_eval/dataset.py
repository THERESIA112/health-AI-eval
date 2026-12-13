from pathlib import Path
import json

class DatasetError(ValueError):
    """数据集格式或内容非法。"""

def load_dataset(dataset_name: str| Path) -> list[dict]:
    """
    Load a dataset from the datasets directory.

    Args:
        dataset_name (str | Path): The name or path of the dataset to load.

    Returns:
        list[dict]: A list of strings representing the dataset entries.
    """
    path = Path(dataset_name)
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    datasets = []       
    for num,line in enumerate(lines, start=1):
        if not line.strip():
            continue
        try:
            dataset = json.loads(line)
        except json.JSONDecodeError as e1:
            raise DatasetError(f"{path.name} 第 {num} 行解析失败: {line.strip()[:60]}")
        datasets.append(dataset)
    if not datasets:
        raise DatasetError(f"{path.name} 没有可用数据")
    
    return datasets

def count_by_category(dataset: list[dict]) -> dict[str,int]:
    """
    Count the number of entries in the database by category.

    Args:
        dataset(list[dict]): A list of dictionaries representing the dataset entries.

    Returns:
        dict[str,int]: A dictionary mapping categories to their entry counts.
    """
    category_counts = {}
    for entry in dataset:
        case = entry.get("category","unknown")
        category_counts[case] = category_counts.get(case,0) + 1
        
    return category_counts

def average_question_length(datasets:list[dict]) -> float:
    """
    Calculate the length of the average question 

    Args:
        dataset(list[dict]): A list of dictionaries representing the dataset entries.

    Returns:
        float: A length of the average question
    """
    length = 0
    if not datasets:
        return 0.0
    else:
        for data in datasets:
            length += len(data.get("question",""))
    length = length / len(datasets)
    return length
            