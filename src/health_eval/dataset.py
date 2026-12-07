from pathlib import Path
import json


def load_dataset(dataset_name: str| Path) -> list[dict]:
    """
    Load a dataset from the datasets directory.

    Args:
        dataset_name (str | Path): The name or path of the dataset to load.

    Returns:
        list[str]: A list of strings representing the dataset entries.
    """
    DATASET_DIR = Path(dataset_name)
    text = DATASET_DIR.read_text(encoding="utf-8")
    lines = text.splitlines()
    datasets = []
    for line in lines:
        if not line.strip():
            continue
        dataset = json.loads(line)
        datasets.append(dataset)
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
    Caculate the length of the average question 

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
        