import { useState, useCallback } from "react";
import { ticketAPI } from "../services/ticketAPI";

export const useFileUpload = () => {
    const [uploading, setUploading] = useState(false);
    const [uploadProgress, setUploadProgress] = useState(0);


    const uploadFile = useCallback(async (file) => {
        setUploading(true);
        setUploadProgress(0);

        try {
            const result = await ticketAPI.uploadFile(file);
            setUploadProgress(100);
            return result;
        } finally {
            setUploading(false);
        }
    }, []);

    return {
        uploading,
        uploadProgress,
        uploadFile,
    };
};

export const useTicketCreation = () => {
    const [creating, setCreating] = useState(false);
    const [progress, setProgress] = useState(0);
    const [creationResults, setCreationResults] = useState(null);

    const createTickets = useCallback(async (tickets, dryRun = false) => {
        setCreating(true);
        setProgress(0);

        try {
            const result = await ticketAPI.createTickets(tickets, dryRun);
            setCreationResults(result.data);
            setProgress(100);
            return result;
        } finally {
            setCreating(false);
        }
    }, []);

    return {
        creating,
        progress,
        creationResults,
        createTickets,
    };
};

export const useProjectFields = () => {
    const [fields, setFields] = useState([]);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState(null);

    const fetchFields = useCallback(async () => {
        setLoading(true);
        setError(null);

        try {
            const result = await ticketAPI.getProjectFields();
            setFields(result.data?.fields || []);
        } catch (err) {
            setError(err.message || "Failed to fetch project fields");
        } finally {
            setLoading(false);
        }
    }, []);

    return {
        fields,
        loading,
        error,
        fetchFields,
    };
};
