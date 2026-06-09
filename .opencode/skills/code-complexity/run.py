import subprocess
import json
import sys
import lizard


def run_radon(file_path):
    result = subprocess.run(
        ["radon", "cc", file_path, "-j"],
        capture_output=True,
        text=True
    )

    return json.loads(result.stdout)


def run_lizard(file_path):
    result = subprocess.run(
        ["lizard", file_path],
        capture_output=True,
        text=True
    )

    return json.loads(result.stdout)


def lizard_to_dict(file_path):
    analysis = lizard.analyze_file(file_path)
    
    functions_data = []

    for func in analysis.function_list:
        functions_data.append({
            "name": func.name,
            "long_name": func.long_name,
            "cyclomatic_complexity": func.cyclomatic_complexity,
            "token_count": func.token_count,
            "parameter_count": func.parameter_count,
            "nloc": func.nloc,
            "start_line": func.start_line
        })
        
    result_dict = {
        "filename": analysis.filename,
        "nloc": analysis.nloc,
        "function_list": functions_data
    }
    
    return result_dict


def main(file_path):
    radon_data = run_radon(file_path)
    lizard_data = lizard_to_dict(file_path)


    output = {
        "radon": radon_data,
        "lizard": lizard_data
    }

    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main(sys.argv[1])