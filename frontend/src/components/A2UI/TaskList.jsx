/**
 * Task list component for A2UI
 */
import React from "react";

export function TaskList({ data }) {
  const { title, items } = data || {};
  
  return (
    <div className="task-list">
      <h4>{title || "Tasks"}</h4>
      {items && Array.isArray(items) && items.length > 0 ? (
        <ul className="tasks">
          {items.map((task) => (
            <li key={task.id} className={`task-item task-${task.status}`}>
              <div className="task-title">{task.title}</div>
              <div className="task-meta">
                {task.due && <span className="task-due">Due: {task.due}</span>}
                {task.status && <span className="task-status">{task.status}</span>}
              </div>
            </li>
          ))}
        </ul>
      ) : (
        <p>No tasks.</p>
      )}
    </div>
  );
}
