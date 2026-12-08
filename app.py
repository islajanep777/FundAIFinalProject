import os

os.environ.setdefault("GRADIO_ANALYTICS_ENABLED", "False")

import gradio as gr
from src.tutor import AITutor


# ==========================================
# WEBSITE DESIGN
# ==========================================

THEME = gr.themes.Soft(
    primary_hue="violet",
    secondary_hue="purple",
    neutral_hue="slate",
    radius_size="lg"
)

CSS = """
.gradio-container {
    max-width: 1150px !important;
    margin: auto !important;
    padding: 28px !important;
}

.hero {
    background: linear-gradient(
        135deg, #31205F, #7552CC
    ) !important;
    border-radius: 24px !important;
    padding: 35px !important;
    margin-bottom: 24px !important;
    color: white !important;
}

.hero h1 {
    font-size: 36px !important;
    font-weight: 800 !important;
    color: white !important;
    margin: 10px 0 !important;
}

.hero p {
    color: #E9DFFF !important;
    font-size: 16px !important;
    line-height: 1.6 !important;
}

.hero-tag {
    color: #E9DFFF !important;
    font-size: 11px !important;
    font-weight: 700 !important;
    letter-spacing: 2px !important;
}

.tutor-panel {
    border: 1px solid var(--border-color-primary) !important;
    background: var(--block-background-fill) !important;
    padding: 24px !important;
    border-radius: 20px !important;
    box-shadow: 0 5px 20px rgba(80, 50, 130, 0.08);
}

#hint-output textarea {
    background: var(--background-fill-secondary) !important;
    border: 1px solid #BBA7F0 !important;
    border-radius: 14px !important;
    font-size: 17px !important;
    line-height: 1.7 !important;
    padding: 18px !important;
}

#get-hint {
    background: linear-gradient(
        135deg, #8B5CF6, #6D28D9
    ) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    min-height: 48px !important;
    font-weight: 700 !important;
}

#get-hint:hover {
    opacity: 0.90;
}

#clear-btn {
    border-radius: 12px !important;
    min-height: 48px !important;
}

.reminder {
    background: var(--background-fill-secondary) !important;
    border-left: 4px solid #8B5CF6 !important;
    border-radius: 10px !important;
    padding: 16px !important;
}

.footer-note {
    padding: 20px !important;
    text-align: center !important;
    font-size: 12px !important;
}

@media (max-width: 600px) {
    .gradio-container {
        padding: 12px !important;
    }

    .hero {
        padding: 22px !important;
    }

    .hero h1 {
        font-size: 28px !important;
    }

    .tutor-panel {
        padding: 16px !important;
    }
}
"""


# ==========================================
# AI TUTOR APPLICATION
# ==========================================

def build_demo(tutor=None):

    tutor = tutor or AITutor()

    levels = [
        "1 — Give me a clue",
        "2 — Explain the concept",
        "3 — Guide my next step"
    ]

    def generate(problem, step, level):
        return tutor.get_hint(
            problem,
            step,
            int(str(level)[0])
        )

    def clear_fields():
        return "", "", levels[0], "", ""

    with gr.Blocks(
        title="AI Tutor | Hints, Not Answers",
        analytics_enabled=False
    ) as demo:

        # Website header

        gr.Markdown(
            """
            # 🎓 AI Tutor.
            YOUR PERSONAL LEARNING COMPANION
            """
        )

        # Hero banner

        gr.HTML(
            """
            <div class="hero-tag">
                FUNDAMENTALS OF ARTIFICIAL INTELLIGENCE
            </div>

            <h1>Think it through.</h1>

            <p>
                Every mistake is a chance to learn.
                Get personalized guidance without
                being given the complete answer.
            </p>

            <p>
                Mathematics &nbsp; • &nbsp;
                Python Programming &nbsp; • &nbsp;
                Step-by-step Hints
            </p>
            """,
            elem_classes=["hero"]
        )

        # Main workspace

        with gr.Row(equal_height=True):

            # Left panel

            with gr.Column(
                scale=1,
                min_width=300,
                elem_classes=["tutor-panel"]
            ):

                gr.Markdown(
                    """
                    ## 01. Your problem

                    Tell us what you're working on.
                    """
                )

                problem = gr.Textbox(
                    label="What are you solving?",
                    placeholder="e.g. Solve 7x + 3 = 31",
                    lines=3,
                    max_lines=6
                )

                step = gr.Textbox(
                    label="Your attempted step",
                    placeholder="e.g. 7x = 31 + 3",
                    lines=3,
                    max_lines=6
                )

                gr.Markdown(
                    """
                    ### Choose your hint level

                    Start with a small clue, then
                    request more guidance if needed.
                    """
                )

                level = gr.Radio(
                    choices=levels,
                    value=levels[0],
                    label="Level of assistance"
                )

                with gr.Row():

                    submit = gr.Button(
                        "✨ Get my hint",
                        variant="primary",
                        elem_id="get-hint",
                        scale=3
                    )

                    clear = gr.Button(
                        "Clear",
                        elem_id="clear-btn",
                        scale=1
                    )

            # Right panel

            with gr.Column(
                scale=1,
                min_width=300,
                elem_classes=["tutor-panel"]
            ):

                gr.Markdown(
                    """
                    ## 02. Your guidance

                    Understand the concept,
                    not just the answer.
                    """
                )

                hint = gr.Textbox(
                    label="💡 Your personalized hint",
                    placeholder=(
                        "Your hint will appear here. "
                        "Enter a problem to get started!"
                    ),
                    lines=7,
                    interactive=False,
                    elem_id="hint-output"
                )

                with gr.Accordion(
                    "🔍 Learning insight and retrieval details",
                    open=True
                ):

                    details = gr.Textbox(
                        label="Retrieval details",
                        placeholder="No result yet.",
                        lines=3,
                        interactive=False
                    )

                gr.Markdown(
                    """
                    **🔄 Now try again!**

                    Revise your attempted step
                    before requesting another hint.
                    """,
                    elem_classes=["reminder"]
                )

        # Practice examples

        gr.Markdown(
            """
            ## 📚 Explore practice problems

            Select an example below to try
            the AI Tutor.
            """
        )

        gr.Examples(
            examples=[
                [
                    "Solve 7x + 3 = 31",
                    "7x = 31 + 3"
                ],
                [
                    "Differentiate x^8",
                    "8x^8"
                ],
                [
                    "Add 2/3 + 3/4",
                    "5/7"
                ],
                [
                    "Check if x equals 12 in Python",
                    "if x = 12:"
                ]
            ],
            inputs=[problem, step],
            label="Practice examples"
        )

        # Responsible AI information

        with gr.Accordion(
            "🛡️ Responsible AI and limitations",
            open=False
        ):

            gr.Markdown(
                """
                **Academic integrity**

                This system provides hints
                instead of complete solutions.

                **Scope**

                Selected algebra, fractions,
                exponents, derivatives,
                percentages and Python mistakes.

                **Limitations**

                A no-match result does not prove
                that an attempted step is correct
                or incorrect.

                Similarity is not confidence.

                **Privacy**

                Do not enter names, grades,
                passwords or other personal data.

                This prototype does not
                intentionally save submitted inputs.
                """
            )

        # Footer

        gr.Markdown(
            """
            ---

            **AI Tutor | Hints, Not Answers**

            Fundamentals of Artificial Intelligence

            Developed by:

            Isla Jane L. Pueblas ·
            Kian Kyle T. Turno ·
            John Errol S. Cardenas

            Powered by TF-IDF and
            a Rule-based Expert System
            """,
            elem_classes=["footer-note"]
        )

        # Button functions

        submit.click(
            fn=generate,
            inputs=[problem, step, level],
            outputs=[hint, details]
        )

        clear.click(
            fn=clear_fields,
            outputs=[
                problem,
                step,
                level,
                hint,
                details
            ]
        )

    return demo


if __name__ == "__main__":
    build_demo().launch(
        theme=THEME,
        css=CSS,
        share=False
    )
