import openai
import gradio as gr

openai.api_key = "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"

messages = [
    {"role": "system", "content": "You are a financial expert specializing in real estate investment and negotiation."}
]

def CustomChatGPT(user_input, chat_history):
    messages.extend(chat_history or [])
    messages.append({"role": "user", "content": user_input})

    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=messages
    )

    ChatGPT_reply = response.choices[0].message.content
    messages.append({"role": "assistant", "content": ChatGPT_reply})

    chat_history = chat_history or []
    chat_history.append({"role": "user", "content": user_input})
    chat_history.append({"role": "assistant", "content": ChatGPT_reply})

    return ChatGPT_reply, chat_history

with gr.Blocks() as demo:
    gr.Markdown("# Intelligent Financial Chatbot")
    chatbot = gr.Chatbot()
    user_input = gr.Textbox(placeholder="Enter your question here...")
    state = gr.State([])
    user_input.submit(CustomChatGPT, inputs=[user_input, state], outputs=[chatbot, state])
    demo.launch(share=True)
