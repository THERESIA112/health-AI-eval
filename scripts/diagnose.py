import json
import sys
from health_eval.dataset import load_dataset,count_by_category,average_question_length

def diagnose(dataset_dir:str|None) -> None:
    if dataset_dir is None:
        dataset_dir = "data/sample_cases.jsonl"
    
    result = {}
    try:
        datasets = load_dataset(dataset_dir)
        total_int = len(datasets)
        by_category_int = count_by_category(datasets)
        avg_question_length_int = average_question_length(datasets)
        result['total'] = total_int
        result['by_category'] = by_category_int
        result['avg_question_length'] = avg_question_length_int
        print(json.dumps(result,ensure_ascii=False, indent=2))        
    except FileNotFoundError:
        print("错误：找不到文件" + dataset_dir,file = sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        datasets_dir = sys.argv[1]
    else:
        datasets_dir = None

    diagnose(datasets_dir)