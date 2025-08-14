from .prompt_chains import make_llm, initial_response, extract_assumptions, judge_assumption, final_synthesis
from .search_tools import web_search
def check_fact(claim: str):
    llm = make_llm()
    step1 = initial_response(llm, claim)
    assumptions = extract_assumptions(llm, claim, step1)
    judgments = []
    collected_results = [] 
    for assumption in assumptions:
        results = web_search(assumption)
        collected_results.extend(results)  
        judgments.append(judge_assumption(llm, assumption, results))
    final = final_synthesis(llm, claim, step1, judgments, collected_results)
    try:
        summary_prompt = (
            "You are a fact-checking assistant. Summarize the following findings "
            "in 3-4 concise sentences without losing important details.\n\n"
            f"Claim: {claim}\n"
            f"Initial Answer: {step1}\n"
            f"Assumptions: {assumptions}\n"
            f"Judgments: {judgments}\n"
            f"Final Synthesis: {final}"
        )
        summary_text = llm.predict(summary_prompt).strip()
    except Exception as e:
        summary_text = f"Summary unavailable due to error: {e}"

    return {
        "initial": step1,
        "assumptions": assumptions,
        "judgments": judgments,
        "final": final,
        "summary": summary_text
    }
