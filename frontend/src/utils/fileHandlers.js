export const validateFile = (file) => {
    const validExtensions = ["xls", "xlsx"];
    const fileExtension = file.name.split(".").pop().toLowerCase();

    if (!validExtensions.includes(fileExtension)) {
        return {
            valid: false,
            error: "Invalid file format. Please upload .xlsx or .xls file.",
        };
    }

    const maxSize = 10 * 1024 * 1024; // 10MB
    if (file.size > maxSize) {
        return {
            valid: false,
            error: "File size exceeds 10MB limit.",
        };
    }

    return { valid: true };
};

export const downloadCSV = (data, filename = "tickets.csv") => {
    const headers = ["Title", "Description", "Assignee", "Labels", "Sprint", "Priority", "Status", "Story Points"];
    const csvContent = [
        headers.join(","),
        ...data.map((row) =>
            headers
                .map((header) => {
                    const value = row[header.toLowerCase()] || "";
                    return typeof value === "string" && value.includes(",") ? `"${value}"` : value;
                })
                .join(",")
        ),
    ].join("\n");

    const element = document.createElement("a");
    element.setAttribute("href", `data:text/csv;charset=utf-8,${encodeURIComponent(csvContent)}`);
    element.setAttribute("download", filename);
    element.style.display = "none";
    document.body.appendChild(element);
    element.click();
    document.body.removeChild(element);
};

export const downloadJSON = (data, filename = "tickets.json") => {
    const jsonString = JSON.stringify(data, null, 2);
    const element = document.createElement("a");
    element.setAttribute("href", `data:application/json;charset=utf-8,${encodeURIComponent(jsonString)}`);
    element.setAttribute("download", filename);
    element.style.display = "none";
    document.body.appendChild(element);
    element.click();
    document.body.removeChild(element);
};
