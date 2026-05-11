import React, { useState } from "react";
import toast, { Toaster } from "react-hot-toast";
import { FileUpload, TemplateDownload } from "../components/FileUpload";
import { TicketTable, CreationResults } from "../components/TicketDisplay";
import { Card, Button, Alert, ProgressBar } from "../components/UI";
import { useFileUpload, useTicketCreation } from "../hooks/useTickets";

const Dashboard = () => {
    const [currentStep, setCurrentStep] = useState("upload"); // upload, preview, create, results
    const [parsedTickets, setParsedTickets] = useState([]);
    const [dryRunMode, setDryRunMode] = useState(false);

    const { uploading, uploadProgress, uploadFile } = useFileUpload();
    const { creationResults, createTickets } = useTicketCreation();
    const stepOrder = ["upload", "preview", "create", "results"];

    // Handle file selection
    const handleFileSelect = async (file, error) => {
        if (error) {
            toast.error(error);
            return;
        }

        setCurrentStep("upload");

        // Upload and parse file
        try {
            const result = await uploadFile(file);

            if (result.success) {
                setParsedTickets(result.data.tickets);
                setCurrentStep("preview");
                toast.success(`Parsed ${result.data.tickets.length} tickets`);
            } else {
                toast.error(result.message || "Failed to parse file");
            }
        } catch (err) {
            const errorMessage = err?.message || err?.error || "Upload failed";
            console.error(errorMessage, err);
            toast.error(errorMessage);
        }
    };

    // Handle ticket creation
    const handleCreateTickets = async () => {
        if (parsedTickets.length === 0) {
            toast.error("No tickets to create");
            return;
        }

        setCurrentStep("create");

        try {
            const result = await createTickets(parsedTickets, dryRunMode);

            if (result.success) {
                setCurrentStep("results");
                toast.success(`${result.data.successful} tickets created successfully!`);
            } else {
                toast.error(result.message || "Ticket creation failed");
            }
        } catch (err) {
            const errorMessage = err?.message || err?.error || "Creation error";
            console.error(errorMessage, err);
            toast.error(errorMessage);
        }
    };

    // Reset to upload
    const handleReset = () => {
        setCurrentStep("upload");
        setParsedTickets([]);
    };

    return (
        <div className="min-h-screen bg-slate-950 bg-[radial-gradient(circle_at_top,_rgba(59,130,246,0.16),_transparent_40%),radial-gradient(circle_at_bottom_right,_rgba(14,165,233,0.12),_transparent_30%)] text-slate-100 py-8">
            <Toaster position="top-right" />

            <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                {/* Header */}
                <div className="mb-10 flex flex-col gap-4 rounded-3xl border border-white/10 bg-white/5 px-6 py-6 backdrop-blur-xl shadow-2xl shadow-slate-950/40 sm:px-8">
                    <div className="inline-flex w-fit items-center gap-2 rounded-full border border-sky-400/20 bg-sky-400/10 px-3 py-1 text-xs font-medium text-sky-200">
                        GitHub Ticket Automation
                    </div>
                    <div>
                        <h1 className="text-4xl font-bold tracking-tight text-white sm:text-5xl">
                            Ticket Automation Dashboard
                        </h1>
                        <p className="mt-3 max-w-2xl text-sm leading-6 text-slate-300 sm:text-base">
                            Upload Excel files, review the parsed tickets, and create GitHub issues in  workspace.
                        </p>
                    </div>
                </div>

                {/* Progress Steps */}
                <div className="mb-8 rounded-2xl border border-white/10 bg-white/5 p-4 shadow-xl shadow-slate-950/30 backdrop-blur">
                    <div className="flex items-center justify-between max-w-2xl">
                        {stepOrder.map((step, idx) => {
                            const currentStepIndex = stepOrder.indexOf(currentStep);
                            const isCurrent = currentStep === step;
                            const isCompleted = currentStepIndex >= idx && currentStepIndex < stepOrder.length - 1;
                            const isConnected = currentStepIndex > idx;
                            let stepClassName = "bg-slate-800 text-slate-400 border border-white/10";

                            if (isCurrent) {
                                stepClassName = "bg-sky-500 text-slate-950 border border-sky-300/40";
                            } else if (isCompleted) {
                                stepClassName = "bg-emerald-500 text-slate-950 border border-emerald-300/40";
                            }

                            return (
                                <div key={step} className="flex items-center">
                                    <div
                                        className={`w-10 h-10 rounded-full flex items-center justify-center font-semibold ${stepClassName}`}
                                    >
                                        {idx + 1}
                                    </div>
                                    {idx < 3 && <div className={`w-12 h-1 mx-2 rounded-full ${isConnected ? "bg-emerald-500" : "bg-slate-700"}`}></div>}
                                </div>
                            );
                        })}
                    </div>
                    <div className="mt-3 flex justify-between text-xs text-slate-400 max-w-2xl">
                        <span>Upload</span>
                        <span>Preview</span>
                        <span>Create</span>
                        <span>Results</span>
                    </div>
                </div>

                {/* Main Content */}
                <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
                    {/* Left Column */}
                    <div className="lg:col-span-2 space-y-6">
                        {/* Upload Section */}
                        {currentStep === "upload" && (
                            <div className="space-y-4">
                                <TemplateDownload />
                                <FileUpload onFileSelect={handleFileSelect} loading={uploading} />
                                {uploadProgress > 0 && uploadProgress < 100 && (
                                    <Card className="border border-white/10 bg-white/5">
                                        <ProgressBar progress={uploadProgress} label="Upload Progress" />
                                    </Card>
                                )}
                            </div>
                        )}

                        {/* Preview Section */}
                        {currentStep === "preview" && (
                            <div className="space-y-4">
                                <Alert type="success" title="Upload Successful" message={`${parsedTickets.length} tickets parsed`} />
                                <TicketTable tickets={parsedTickets} preview={true} />
                                <div className="flex gap-3">
                                    <Button onClick={() => setCurrentStep("upload")} variant="secondary">
                                        ← Change File
                                    </Button>
                                    <Button onClick={handleCreateTickets} className="flex-1">
                                        Proceed to Create →
                                    </Button>
                                </div>

                                {/* Dry Run Option */}
                                <Card className="border border-sky-400/20 bg-sky-400/10">
                                    <label className="flex items-center gap-3 cursor-pointer">
                                        <input
                                            type="checkbox"
                                            checked={dryRunMode}
                                            onChange={(e) => setDryRunMode(e.target.checked)}
                                            className="w-4 h-4"
                                        />
                                        <span className="font-medium text-slate-200">
                                            🔍 Dry Run Mode (Test without creating tickets)
                                        </span>
                                    </label>
                                </Card>
                            </div>
                        )}

                        {/* Create Section */}
                        {currentStep === "create" && (
                            <Card className="border border-white/10 bg-white/5 text-center">
                                <div className="py-12">
                                    <div className="mx-auto mb-4 h-12 w-12 animate-spin rounded-full border-4 border-slate-700 border-t-sky-400"></div>
                                    <p className="text-lg font-semibold text-white">Creating tickets...</p>
                                    <p className="mt-2 text-sm text-slate-400">
                                        {dryRunMode ? "Running in DRY RUN mode" : " Connecting to GitHub"}
                                    </p>
                                </div>
                            </Card>
                        )}

                        {/* Results Section */}
                        {currentStep === "results" && creationResults && (
                            <div className="space-y-4">
                                <CreationResults results={creationResults} />
                                <div className="flex gap-3">
                                    <Button onClick={handleReset} variant="secondary">
                                        ← Create More Tickets
                                    </Button>
                                    <Button
                                        onClick={() => {
                                            const data = JSON.stringify(creationResults, null, 2);
                                            const element = document.createElement("a");
                                            element.setAttribute(
                                                "href",
                                                `data:application/json;charset=utf-8,${encodeURIComponent(data)}`
                                            );
                                            element.setAttribute("download", `results-${Date.now()}.json`);
                                            document.body.appendChild(element);
                                            element.click();
                                            element.remove();
                                        }}
                                        className="flex-1"
                                    >
                                        📥 Download Results
                                    </Button>
                                </div>
                            </div>
                        )}
                    </div>
                </div>
            </div>
        </div>
    );
};

export default Dashboard;
