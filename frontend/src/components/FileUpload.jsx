/* eslint-disable react/prop-types */
import React, { useCallback } from "react";
import { useDropzone } from "react-dropzone";
import { Card, Button } from "./UI";
import { validateFile } from "../utils/fileHandlers";

export const FileUpload = ({ onFileSelect, loading = false }) => {
    const handleDrop = useCallback(
        (acceptedFiles) => {
            if (acceptedFiles.length > 0) {
                const file = acceptedFiles[0];
                const validation = validateFile(file);

                if (!validation.valid) {
                    onFileSelect(null, validation.error);
                    return;
                }

                onFileSelect(file, null);
            }
        },
        [onFileSelect]
    );

    const { getRootProps, getInputProps, isDragActive } = useDropzone({
        onDrop: handleDrop,
        accept: {
            "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet": [".xlsx"],
            "application/vnd.ms-excel": [".xls"],
        },
        disabled: loading,
    });

    return (
        <Card className="text-center border-2 border-dashed border-sky-400/40 bg-white/5 cursor-pointer hover:border-sky-300/80 transition"
            {...getRootProps()}>
            <input {...getInputProps()} />

            <div className="py-12">
                {loading ? (
                    <div className="text-slate-300">
                        <p className="text-lg font-semibold">Uploading file...</p>
                        <p className="text-sm text-slate-400 mt-2">Please wait</p>
                    </div>
                ) : (
                    <>
                        <svg
                            className={`mx-auto h-12 w-12 mb-4 ${isDragActive ? "text-sky-300" : "text-slate-400"}`}
                            stroke="currentColor"
                            fill="none"
                            viewBox="0 0 48 48"
                        >
                            <path
                                d="M28 8H12a4 4 0 00-4 4v20a4 4 0 004 4h24a4 4 0 004-4V20m-14-8v16m-6-6l6-6 6 6"
                                strokeWidth="2"
                                strokeLinecap="round"
                                strokeLinejoin="round"
                            />
                        </svg>

                        <p className="text-lg font-semibold text-white mb-2">
                            {isDragActive ? "Drop your Excel file here" : "Drag Excel file here or click to select"}
                        </p>
                        <p className="text-sm text-slate-400">.xlsx and .xls files accepted (Max 10MB)</p>
                    </>
                )}
            </div>
        </Card>
    );
};

export const TemplateDownload = () => {
    const downloadTemplate = () => {
        const templateData = [
            ["Title", "Description", "Assignee", "Labels", "Sprint", "Priority", "Status", "Story Points"],
            [
                "Login Bug",
                "Fix login redirect issue",
                "diya",
                "bug,backend",
                "Sprint 12",
                "High",
                "Todo",
                "3",
            ],
            [
                "Add Dashboard",
                "Create main dashboard page",
                "user2",
                "feature,frontend",
                "Sprint 13",
                "Medium",
                "In Progress",
                "5",
            ],
        ];

        const csvContent = templateData
            .map((row) => row.map((cell) => (typeof cell === "string" && cell.includes(",") ? `"${cell}"` : cell)).join(","))
            .join("\n");

        const element = document.createElement("a");
        element.setAttribute("href", `data:text/csv;charset=utf-8,${encodeURIComponent(csvContent)}`);
        element.setAttribute("download", "ticket_template.csv");
        element.style.display = "none";
        document.body.appendChild(element);
        element.click();
        element.remove();
    };

    return (
        <div className="mb-6">
            <Button onClick={downloadTemplate} variant="secondary" size="sm">
                📥 Download Template
            </Button>
        </div>
    );
};
