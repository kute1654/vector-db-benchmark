import json
import os
from common import walk_result_file_paths

for file in walk_result_file_paths(root_path=os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "results", "vector-db-benchmark")):
    with open(file, 'r') as f:
        data = json.load(f)
    data['meta']['monthly_cost'] = 208.82

    with open(file, 'w') as f:
        json.dump(data, f, indent=2)
