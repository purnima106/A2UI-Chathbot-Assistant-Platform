/**
 * Table view component for A2UI
 */
import React from "react";

export function TableView({ data }) {
  const rows = data?.rows || [];
  const cols = data?.columns || [];
  return (
    <div className="table-view">
      <h4>{data?.title || "Table"}</h4>
      <table>
        <thead>
          <tr>{cols.map((c, i) => <th key={i}>{c}</th>)}</tr>
        </thead>
        <tbody>
          {rows.map((r, i) => (
            <tr key={i}>{r.map((cell, j) => <td key={j}>{cell}</td>)}</tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
