import gradio as gr
from src.fact_checker import check_fact

def run(claim):
    if not claim.strip():
        return "Please enter a claim."
    out = check_fact(claim)
    return f"Initial: {out['initial']}\n\nFinal: {out['final']}"

iface = gr.Interface(fn=run, inputs="text", outputs="text")
iface.launch()