
import gradio as gr

def chatbot(message, history):
    return "Hello! I am MY AI. How can I help you today?"

demo = gr.ChatInterface(
    fn=chatbot,
    title="MY AI",
    description="Your personal AI assistant."
)

demo.launch()
