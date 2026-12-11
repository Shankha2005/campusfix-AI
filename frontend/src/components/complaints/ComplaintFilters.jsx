import SearchInput from "../forms/SearchInput.jsx";
import SelectInput from "../forms/SelectInput.jsx";

function ComplaintFilters({ filters, onFilterChange }) {
  const handleChange = (event) => {
    onFilterChange({
      ...filters,
      [event.target.name]: event.target.value
    });
  };

  return (
    <div className="filter-bar">
      <SearchInput
        value={filters.search}
        onChange={(event) =>
          onFilterChange({
            ...filters,
            search: event.target.value
          })
        }
        placeholder="Search complaints..."
      />

      <SelectInput
        name="status"
        value={filters.status}
        onChange={handleChange}
        options={[
          { value: "", label: "All Status" },
          { value: "Submitted", label: "Submitted" },
          { value: "Assigned", label: "Assigned" },
          { value: "In Progress", label: "In Progress" },
          { value: "Resolved", label: "Resolved" },
          { value: "Reopened", label: "Reopened" },
          { value: "Rejected", label: "Rejected" }
        ]}
      />

      <SelectInput
        name="priority"
        value={filters.priority}
        onChange={handleChange}
        options={[
          { value: "", label: "All Priority" },
          { value: "Critical", label: "Critical" },
          { value: "High", label: "High" },
          { value: "Medium", label: "Medium" },
          { value: "Low", label: "Low" }
        ]}
      />
    </div>
  );
}

export default ComplaintFilters;