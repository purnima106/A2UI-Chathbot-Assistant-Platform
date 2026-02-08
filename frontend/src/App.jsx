import { ChatWindow } from "./components/Chat/ChatWindow";
import "./App.css";

function App() {
  return (
    <div className="app">
      <header className="header">
        <div className="logo">A2UI Assistant</div>
      </header>
      <div className="chat-container">
        <ChatWindow />
      </div>
    </div>
  );
}

export default App;
