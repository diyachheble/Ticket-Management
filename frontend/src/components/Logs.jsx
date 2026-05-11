import React, { useState } from "react";
import { Card, Button, Alert, Badge } from "./UI";
import { formatDate } from "../utils/helpers";

export const LogsPanel = ({ logs = [], resultSummary = null }) => {
    const [expandedLog, setExpandedLog] = useState(null);
    const [filterLevel, setFilterLevel] = useState("all");

    const logLevels = ["error", "warning", "info", "success"];
    const filteredLogs = filterLevel === "all" ? logs : logs.filter((log) => log.level === filterLevel);

    return (
        <Card>
            <div className="mb-4">
                <div className="flex justify-between items-center mb-4">
                    <h3 className="text-lg font-semibold">Logs</h3>
                    <div className="flex gap-2">
                        {["all", ...logLevels].map((level) => (
                            <button
                                key={level}
                                onClick={() => setFilterLevel(level)}
                                className={`px-3 py-1 text-xs rounded transition ${filterLevel === level
                                        ? "bg-blue-600 text-white"
                                        : "bg-gray-200 text-gray-700 hover:bg-gray-300"
                                    }`}
                            >
                                {level.charAt(0).toUpperCase() + level.slice(1)}
                            </button>
                        ))}
                    </div>
                </div>
            </div>

            {resultSummary && (
                <Alert
                    type="info"
                    title="Summary"
                    message={`${resultSummary.successful} successful, ${resultSummary.failed} failed`}
                />
            )}

            <div className="space-y-2 max-h-96 overflow-y-auto">
                {filteredLogs.length === 0 ? (
                    <p className="text-gray-500 text-center py-8">No logs to display</p>
                ) : (
                    filteredLogs.map((log, idx) => (
                        <div
                            key={idx}
                            className={`p-3 rounded border-l-4 cursor-pointer transition ${log.level === "error"
                                    ? "border-l-red-500 bg-red-50"
                                    : log.level === "warning"
                                        ? "border-l-yellow-500 bg-yellow-50"
                                        : log.level === "success"
                                            ? "border-l-green-500 bg-green-50"
                                            : "border-l-blue-500 bg-blue-50"
                                }`}
                            onClick={() =>
                                setExpandedLog(expandedLog === idx ? null : idx)
                            }
                        >
                            <div className="flex justify-between items-start">
                                <div className="flex-1">
                                    <div className="flex items-center gap-2">
                                        <Badge
                                            variant={
                                                log.level === "error"
                                                    ? "red"
                                                    : log.level === "warning"
                                                        ? "yellow"
                                                        : log.level === "success"
                                                            ? "green"
                                                            : "blue"
                                            }
                                        >
                                            {log.level.toUpperCase()}
                                        </Badge>
                                        <span className="text-xs text-gray-500">{formatDate(log.timestamp)}</span>
                                    </div>
                                    <p className="text-sm font-medium text-gray-900 mt-1">{log.message}</p>
                                </div>
                                <span className="text-gray-400">{expandedLog === idx ? "▼" : "▶"}</span>
                            </div>

                            {expandedLog === idx && log.details && (
                                <div className="mt-2 pt-2 border-t text-xs text-gray-600 bg-gray-100 p-2 rounded font-mono overflow-x-auto">
                                    {typeof log.details === "string"
                                        ? log.details
                                        : JSON.stringify(log.details, null, 2)}
                                </div>
                            )}
                        </div>
                    ))
                )}
            </div>

            <Button
                onClick={() => {
                    const logsText = filteredLogs
                        .map((log) => `[${log.level.toUpperCase()}] ${log.message}`)
                        .join("\n");
                    const element = document.createElement("a");
                    element.setAttribute(
                        "href",
                        `data:text/plain;charset=utf-8,${encodeURIComponent(logsText)}`
                    );
                    element.setAttribute("download", `logs-${Date.now()}.txt`);
                    document.body.appendChild(element);
                    element.click();
                    document.body.removeChild(element);
                }}
                variant="secondary"
                size="sm"
                className="mt-4 w-full"
            >
                📥 Download Logs
            </Button>
        </Card>
    );
};

export const StatusIndicator = ({ status = "idle", message = "" }) => {
    const statusConfig = {
        idle: { color: "gray", icon: "○" },
        uploading: { color: "blue", icon: "⟳" },
        processing: { color: "purple", icon: "⟳" },
        success: { color: "green", icon: "✓" },
        error: { color: "red", icon: "✕" },
    };

    const config = statusConfig[status] || statusConfig.idle;

    return (
        <div className={`text-${config.color}-600 flex items-center gap-2`}>
            <span className={status !== "idle" ? "animate-spin" : ""}>{config.icon}</span>
            <span className="text-sm font-medium">{message || status}</span>
        </div>
    );
};
