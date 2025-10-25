import React from "react";

export default function FilterPanel() {
  return (
    <div style={{ marginBottom: "1rem" }}>
      <h3>Filter Products</h3>
      <select>
        <option>Tag</option>
        <option>Title Contains</option>
        <option>Title Starts With</option>
        <option>Title Ends With</option>
        <option>Collection</option>
      </select>
      <input placeholder="Enter filter value..." style={{ marginLeft: "10px" }} />
      <button style={{ marginLeft: "10px" }}>Fetch Products</button>
    </div>
  );
}
