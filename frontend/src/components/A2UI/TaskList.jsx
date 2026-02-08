/**
 * Task list component for A2UI
 */
import React from "react";

export function TaskList({ data }) {
  return (
    <div className="task-list">
      <h4>{data?.title || "Tasks"}</h4>
      <ul>
        {(data?.tasks || []).map((t, i) => (
          <li key={i}>{t}</li>
        ))}
      </ul>
    </div>
  );
}
