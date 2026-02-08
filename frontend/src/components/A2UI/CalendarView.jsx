/**
 * Calendar view component for A2UI
 */
import React from "react";

export function CalendarView({ data }) {
  const { title, items } = data || {};
  
  return (
    <div className="calendar-view">
      <h4>{title || "Calendar"}</h4>
      {items && Array.isArray(items) && items.length > 0 ? (
        <div className="calendar-events">
          {items.map((event) => (
            <div key={event.id} className="calendar-event">
              <div className="event-header">
                <strong>{event.title}</strong>
              </div>
              <div className="event-details">
                <span className="event-time">
                  {event.start && new Date(event.start).toLocaleString()}
                </span>
                {event.location && <span className="event-location">📍 {event.location}</span>}
              </div>
            </div>
          ))}
        </div>
      ) : (
        <p>No events scheduled.</p>
      )}
    </div>
  );
}

