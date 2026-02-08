/**
 * Chat input component
 */
import React, { useState } from "react";

export function ChatInput({ onSend }) {
  const [value, setValue] = useState("");

  function submit(e) {
    e.preventDefault();
    if (!value.trim()) return;
    onSend(value.trim());
    setValue("");
  }

  return (
    <form className="chat-input" onSubmit={submit}>
      <input value={value} onChange={(e) => setValue(e.target.value)} placeholder="Type a message" />
      <button type="submit">Send</button>
    </form>
  );
}
