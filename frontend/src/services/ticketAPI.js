import apiClient from "./apiClient";

export const ticketAPI = {
    // Upload Excel file
    uploadFile: async (file) => {
        const formData = new FormData();
        formData.append("file", file);

        try {
            const response = await apiClient.post("/api/upload", formData, {
                headers: {
                    "Content-Type": "multipart/form-data",
                },
            });
            return response.data;
        } catch (error) {
            throw error.response?.data || { error: error.message };
        }
    },

    // Create tickets
    createTickets: async (tickets, dryRun = false) => {
        try {
            const response = await apiClient.post("/api/create-tickets", {
                tickets,
                dry_run: dryRun,
            });
            return response.data;
        } catch (error) {
            throw error.response?.data || { error: error.message };
        }
    },

    // Get project fields
    getProjectFields: async () => {
        try {
            const response = await apiClient.get("/api/project-fields");
            return response.data;
        } catch (error) {
            throw error.response?.data || { error: error.message };
        }
    },

    // Health check
    healthCheck: async () => {
        try {
            const response = await apiClient.get("/api/health");
            return response.data;
        } catch (error) {
            throw error.response?.data || { error: error.message };
        }
    },
};

export default ticketAPI;
