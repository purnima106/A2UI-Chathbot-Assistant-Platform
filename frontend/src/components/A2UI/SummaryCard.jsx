/**
 * Summary card component for A2UI
 */
import React from "react";

export function SummaryCard({ data }) {
  if (!data) return null;
  return (
    <div className="summary-card">
      <h3>{data.title}</h3>
      {data.items ? (
        <ul>
          {data.items.map((it, i) => (
            <li key={i}><strong>{it.label}:</strong> {it.value}</li>
          ))}
        </ul>
      ) : (
        <p>{data.text}</p>
      )}
    </div>
  );
}
