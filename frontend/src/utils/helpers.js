export const formatDate = (date) => {
    return new Date(date).toLocaleString();
};

export const formatDuration = (seconds) => {
    if (seconds < 60) {
        return `${seconds.toFixed(2)}s`;
    }
    const minutes = Math.floor(seconds / 60);
    const secs = (seconds % 60).toFixed(2);
    return `${minutes}m ${secs}s`;
};

export const getStatusColor = (status) => {
    const colors = {
        success: "bg-green-100 text-green-800",
        error: "bg-red-100 text-red-800",
        warning: "bg-yellow-100 text-yellow-800",
        info: "bg-blue-100 text-blue-800",
        pending: "bg-gray-100 text-gray-800",
        processing: "bg-purple-100 text-purple-800",
    };
    return colors[status] || colors.info;
};

export const getStatusBadgeClass = (status) => {
    const classes = {
        success: "bg-green-500",
        error: "bg-red-500",
        warning: "bg-yellow-500",
        info: "bg-blue-500",
        pending: "bg-gray-500",
        processing: "bg-purple-500",
    };
    return classes[status] || classes.info;
};

export const truncateText = (text, length = 50) => {
    if (text.length <= length) return text;
    return text.substring(0, length) + "...";
};

export const parseCSV = (csvText) => {
    const lines = csvText.trim().split("\n");
    return lines.map((line) => line.split(",").map((cell) => cell.trim()));
};
