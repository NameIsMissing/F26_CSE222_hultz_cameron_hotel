import requests
import json
import datetime
from pathlib import Path

import tkinter as tk
from tkinter import messagebox

import gui.window_utilities as WinUtils

from data.hotel_data import HotelData

invoke_url = "https://integrate.api.nvidia.com/v1/chat/completions"
stream = True

headers = {
    "Authorization": f"Bearer NVIDIA_API_KEY_HERE",
    "Accept": "text/event-stream" if stream else "application/json",
}

payload = {
    "model": "thinkingmachines/inkling-2-mini",
    "messages": [
        {
            "role": "system",
            "content": f"""You are an assistant for a hotel reservation system.
                        You will answer questions about the hotel room availability.
                        You do not have the ability to book any rooms or provide information
                        beyond what is given to you. Today's date is {datetime.date.today().isoformat()}."""
        },
        {
            "role": "system",
            "content": "hotel data here"
        },
        {
            "role": "user",
            "content": "user message goes here"
        }
    ],
    "temperature": 1,
    "top_p": 1,
    "max_tokens": 1024,
    "stream": stream,
    "reasoning_effort": "high"
}

def get_api_key() -> bool:
    api_key_path = Path(__file__).resolve().parent.parent / "data" / "api_key.txt"

    api_key = ""

    try:
        api_key = api_key_path.read_text(encoding="utf-8").strip()
        if api_key == "NVIDIA_API_KEY_HERE":
            messagebox.showerror("NVIDIA API Key Missing", f"Put your API key in {api_key_path} to use the chatbot.")
        else:
            headers["Authorization"] = f"Bearer {api_key}"
            return True
    except FileNotFoundError:
        with open(api_key_path, "w", encoding="utf-8") as f:
            f.write("NVIDIA_API_KEY_HERE")

    if not api_key:
        messagebox.showerror("NVIDIA API Key Missing", f"Put your API key in {api_key_path} to use the chatbot.")

    return False

class ChatbotWindow:
    def __init__(self):
        self.initialized = False

        if not get_api_key():
            return

        self.root = tk.Toplevel()

        WinUtils.setup_window(self.root, "Chatbot", 300, 400)

        self.root.rowconfigure(0, weight=5)
        self.root.rowconfigure(1, weight=1)

        self.root.columnconfigure(0, weight=5)
        self.root.columnconfigure(1, weight=1)

        response_frame = tk.Frame(self.root, bg=WinUtils.BG_COLOR_DARK)
        response_frame.grid(row=0, column=0, rowspan=1, columnspan=2, **WinUtils.WIDGET_DEFAULTS)
        response_frame.rowconfigure(0, weight=1)
        response_frame.columnconfigure(0, weight=1)

        self.response_text = tk.Text(response_frame, wrap="word", bg=WinUtils.BG_COLOR_LIGHT, fg=WinUtils.TEXT_COLOR)
        self.response_text.grid(row=0, column=0, **WinUtils.WIDGET_DEFAULTS)

        self.response_text.tag_configure("chatbot", foreground="#FFFFFF")
        self.response_text.tag_configure("chatbot_text", foreground="#FFFFFF")
        self.response_text.tag_configure("user", foreground="#909090")
        self.response_text.tag_configure("user_text", foreground="#909090", font=("TkDefaultFont", 10, "italic"))

        self.response_text.insert("1.0", "[CHATBOT]: Hello! I can answer simple questions about room availability, but I cannot book rooms or provide information beyond what is given to me. Please ask me your question about the hotel room availability.", "chatbot")

        self.response_text.config(state="disabled")

        self.input_entry = tk.Entry(self.root, bg=WinUtils.BG_COLOR_LIGHT, fg=WinUtils.TEXT_COLOR)
        self.input_entry.grid(row=1, column=0, ipady=20, **WinUtils.WIDGET_DEFAULTS)
        self.input_entry.bind("<Return>", lambda _: self.send_message())

        self.send_button = tk.Button(self.root, text=">", command=self.send_message, **WinUtils.BUTTON_CONFIG)
        self.send_button.grid(row=1, column=1, **WinUtils.WIDGET_DEFAULTS)

        self.initialized = True

    def send_message(self):
        user_input = self.input_entry.get().strip()
        if not user_input:
            return

        self.response_text.config(state="normal")
        self.response_text.insert("end", f"\n\n[YOU]: ", "user")
        self.response_text.insert("end", f"{user_input}\n", "user")
        self.response_text.config(state="disabled")

        self.input_entry.delete(0, tk.END)
        self.input_entry.config(state="disabled")
        self.send_button.config(text="...", state="disabled")
        self.root.update_idletasks()

        try:
            response = self.get_response(user_input)
        finally:
            self.input_entry.config(state="normal")
            self.send_button.config(text=">", state="normal")

        if response == "":
            response = "I'm sorry, I couldn't generate a response. Please try another question."

        self.response_text.config(state="normal")
        self.response_text.insert("end", f"\n[CHATBOT]: ", "chatbot")
        self.response_text.insert("end", f"{response}", "chatbot")
        self.response_text.config(state="disabled")

        self.response_text.see("end")

    @staticmethod
    def get_response(prompt: str) -> str:
        payload["messages"][1]["content"] = "BEGIN HOTEL DATA\n" + HotelData.to_json() + "\nEND HOTEL DATA"
        payload["messages"][2]["content"] = prompt

        response = requests.post(invoke_url, headers=headers, json=payload, stream=stream)
        response.raise_for_status()

        if stream:
            return ChatbotWindow.get_contents(response)
        else:
            json_data = response.json()
            return json_data["choices"][0]["message"]["content"]
    
    @staticmethod
    def get_contents(stream) -> str:
        reasoning_text = []
        result = []
        for line in stream.iter_lines():
            if line:
                decoded_line = line.decode("utf-8")
                if decoded_line.startswith("data: "):
                    data = decoded_line[6:]
                    if data == "[DONE]":
                        break
                    json_data = json.loads(data)
                    for choice in json_data.get("choices", []):
                        reasoning = choice.get("delta", {}).get("reasoning_content")
                        if reasoning:
                            reasoning_text.append(reasoning)
                        content = choice.get("delta", {}).get("content")
                        if content:
                            result.append(content)
        return "".join(result)