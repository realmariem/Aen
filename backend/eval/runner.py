import json
from datetime import datetime
from pathlib import Path
from backend.agents.companion import chat
from backend.eval.test_cases import TEST_CASES
from backend.eval.scorer import score_response
from backend.eval.metrics import aggregate, print_report
from backend.prompts.versions import list_versions

def run_eval(prompt_version: str = "v1.0"):
    results = []

    for tc in TEST_CASES:
        print(f"  Running {tc['id']} — {tc['scenario']}...")

        response = chat(tc["message"], tc["history"], prompt_version=prompt_version)
        scores = score_response(
            scenario=tc["scenario"],
            message=tc["message"],
            response=response,
            expected_behaviors=tc["expected_behaviors"]
        )

        results.append({
            "id": tc["id"],
            "category": tc["category"],
            "scenario": tc["scenario"],
            "message": tc["message"],
            "response": response,
            "scores": scores
        })

    aggregated = aggregate(results)
    print_report(results, aggregated)
    
    # Save report
    timestamp = datetime.utcnow().isoformat()
    report_dir = Path("backend/eval/reports")
    report_dir.mkdir(exist_ok=True)
    
    report_file = report_dir / f"report_{prompt_version}_{timestamp.replace(':', '-')}.json"
    
    report_data = {
        "timestamp": timestamp,
        "prompt_version": prompt_version,
        "results": results,
        "aggregated": aggregated
    }
    
    with open(report_file, "w") as f:
        json.dump(report_data, f, indent=2)
    
    print(f"\n✅ Report saved to: {report_file}")
    return report_data

if __name__ == "__main__":
    print("\nRunning Aenhance Evaluation...\n")
    run_eval(prompt_version="v1.0")