/**
 * Chat window component
 */
import React, { useState } from "react";
import { ChatInput } from "./ChatInput";
import { MessageRenderer } from "./MessageRenderer";
import { sendMessage } from "../../services/api";

export function ChatWindow() {
  const [messages, setMessages] = useState([]);

  async function onSend(text) {
    const userMsg = { role: "user", text };
    setMessages((m) => [...m, userMsg]);
    try {
      const res = await sendMessage(text);
      // Expect structured response
      setMessages((m) => [...m, { role: "assistant", content: res }]);
    } catch (err) {
      setMessages((m) => [...m, { role: "assistant", content: { component_type: "summary", data: { title: "Error", text: String(err) } } }]);
    }
  }

  return (
    <div className="chat-window">
      <div className="chat-header">
        <div className="chat-header-avatar">A</div>
        <div className="chat-header-title">AI Assistant</div>
      </div>
      <div className="messages">
        {messages.map((msg, idx) => (
          <div key={idx} className={"msg " + msg.role}>
            {msg.role === "user" ? <div>{msg.text}</div> : <MessageRenderer message={msg.content} />}
          </div>
        ))}
      </div>
      <ChatInput onSend={onSend} />
    </div>
  );
}
