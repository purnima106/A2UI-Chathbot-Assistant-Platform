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
