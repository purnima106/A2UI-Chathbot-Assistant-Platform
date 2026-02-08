/**
 * Calendar view component for A2UI
 */
import React from "react";

export function CalendarView({ data }) {
  return (
    <div className="calendar-view">
      <h4>{data?.title || "Calendar"}</h4>
      <pre>{JSON.stringify(data, null, 2)}</pre>
    </div>
  );
}
