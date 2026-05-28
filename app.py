import gradio as gr
import os
from openai import OpenAI

# System prompt for the LLM
SYSTEM_PROMPT = (
    "You are an expert tutor. Given lecture notes, generate a structured study guide "
    "including key concepts, practice questions, and a concept map (as text). "
    "Use markdown formatting for headings and lists."
)

def generate_study_guide(notes_text: str) -> str:
    """
    Takes messy lecture notes text and returns a structured study guide.
    """
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return (
            "⚠️ OpenAI API key not found. Please set the OPENAI_API_KEY "
            "environment variable in this Space's secrets to enable inference."
        )
    try:
        client = OpenAI(api_key=api_key)
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Lecture notes:\n\n{notes_text}"},
        ]
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            temperature=0.7,
            max_tokens=2048,
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error generating study guide: {str(e)}"

# Example inputs (two different note snippets)
example_1 = (
    "Systems & Infrastructure Lecture 3: Load Balancing\n"
    "- Types: round-robin, least connections, IP hash\n"
    "- Health checks: active vs passive\n"
    "- Sticky sessions (session affinity) vs stateless\n"
    "- L4 vs L7 load balancers\n"
    "- Auto-scaling groups and ELB integration\n"
    "- Example: Nginx config snippet: upstream backend { server 10.0.0.1:80; server 10.0.0.2:80; }"
)
example_2 = (
    "Distributed Systems: CAP Theorem\n"
    "- Consistency: all nodes see same data at same time\n"
    "- Availability: every request gets a response (non-error)\n"
    "- Partition tolerance: system continues despite network partitions\n"
    "- Trade-offs: choose 2 out of 3\n"
    "- Examples: CP (HBase), AP (Cassandra), CA (single-node RDBMS)\n"
    "- PACELC extension: else trade-off between latency and consistency"
)

# Build the Gradio interface
demo = gr.Interface(
    fn=generate_study_guide,
    inputs=gr.Textbox(
        lines=15,
        placeholder="Paste your messy lecture notes, transcripts, or extracted PDF text here...",
        label="Lecture Notes",
    ),
    outputs=gr.Markdown(label="Study Guide, Practice Questions & Concept Map"),
    title="📚 Study Guide Generator",
    description=(
        "Upload messy lecture notes, PDFs, or recording transcripts—the system extracts key concepts "
        "and generates structured study guides, practice questions, and concept maps in seconds. "
        "Built for the Systems & Infrastructure track."
    ),
    examples=[
        [example_1],
        [example_2],
    ],
    allow_flagging="never",
)

if __name__ == "__main__":
    demo.launch()
# hmm
# not sure why
# nudge
# fix later
# tweak
