import React from "react";

export default function TemplateSelector() {
  return (
    <div style={{ marginBottom: "1rem" }}>
      <h3>Choose Template</h3>
      <select>
        <option value="">Default</option>
        <option value="custom">Custom</option>
      </select>
      <button style={{ marginLeft: "10px" }}>Apply Template</button>
    </div>
  );
}
