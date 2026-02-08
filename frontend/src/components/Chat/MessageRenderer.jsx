/**
 * Message renderer component
 */
import React from "react";
import { SummaryCard } from "../A2UI/SummaryCard";
import { CalendarView } from "../A2UI/CalendarView";
import { TaskList } from "../A2UI/TaskList";
import { TableView } from "../A2UI/TableView";

export function MessageRenderer({ message }) {
  if (!message) return null;

  // Handle new A2UI envelope format (version + components array)
  if (message.version === "1.0" && Array.isArray(message.components)) {
    return (
      <div className="a2ui-components">
        {message.components.map((component) => (
          <RenderComponent key={component.id} component={component} />
        ))}
      </div>
    );
  }

  // Fallback for old format (component_type + data)
  const type = message.component_type || message.componentType || "summary";
  const data = message.data || message;

  switch (type) {
    case "summary":
      return <SummaryCard data={data} />;
    case "calendar":
      return <CalendarView data={data} />;
    case "task_list":
      return <TaskList data={data} />;
    case "table":
      return <TableView data={data} />;
    default:
      return <pre>{JSON.stringify(message, null, 2)}</pre>;
  }
}

function RenderComponent({ component }) {
  const { type, title, content, items } = component;

  switch (type) {
    case "summary":
      return <SummaryCard data={{ title, text: content }} />;
    case "calendar":
      return <CalendarView data={{ title, items }} />;
    case "task_list":
      return <TaskList data={{ title, items }} />;
    case "text":
      return <div className="text-component"><p>{content}</p></div>;
    case "table":
      return <TableView data={{ title, items }} />;
    default:
      return <pre>{JSON.stringify(component, null, 2)}</pre>;
  }
}
