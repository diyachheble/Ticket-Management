/* eslint-disable react/prop-types */
import React from "react";
import { Card, Badge, LoadingSpinner } from "./UI";
import { formatDuration } from "../utils/helpers";

export const TicketTable = ({ tickets = [], loading = false, preview = true }) => {
    if (loading) {
        return (
            <Card className="text-center">
                <LoadingSpinner />
                <p className="text-slate-300 mt-4">Loading tickets...</p>
            </Card>
        );
    }

    if (!tickets || tickets.length === 0) {
        return (
            <Card className="text-center text-slate-400">
                <p>No tickets to display</p>
            </Card>
        );
    }

    const displayTickets = tickets.slice(0, preview ? 10 : undefined);

    return (
        <Card>
            <div className="mb-4 flex justify-between items-center">
                <h3 className="text-lg font-semibold text-white">
                    Tickets ({tickets.length})
                </h3>
                {preview && tickets.length > 10 && (
                    <Badge variant="blue">{tickets.length - 10} more...</Badge>
                )}
            </div>

            <div className="overflow-x-auto">
                <table className="w-full text-sm">
                    <thead>
                        <tr className="border-b border-white/10">
                            <th className="text-left py-2 px-2 font-semibold text-slate-300">Title</th>
                            <th className="text-left py-2 px-2 font-semibold text-slate-300">Assignee</th>
                            <th className="text-left py-2 px-2 font-semibold text-slate-300">Labels</th>
                            <th className="text-left py-2 px-2 font-semibold text-slate-300">Priority</th>
                            <th className="text-left py-2 px-2 font-semibold text-slate-300">Story Points</th>
                        </tr>
                    </thead>
                    <tbody>
                        {displayTickets.map((ticket) => {
                            const ticketKey = `${ticket.title}-${ticket.assignee || "unassigned"}`;

                            return (
                                <tr key={ticketKey} className="border-b border-white/5 hover:bg-white/5">
                                    <td className="py-2 px-2">
                                        <span className="font-medium text-white">{ticket.title}</span>
                                    </td>
                                    <td className="py-2 px-2">
                                        {ticket.assignee ? (
                                            <Badge variant="blue">{ticket.assignee}</Badge>
                                        ) : (
                                            <span className="text-slate-500">-</span>
                                        )}
                                    </td>
                                    <td className="py-2 px-2">
                                        {ticket.labels && (
                                            <span className="flex flex-wrap gap-1">
                                                {ticket.labels.split(",").map((label) => (
                                                    <Badge key={label.trim()} variant="gray" className="text-xs">
                                                        {label.trim()}
                                                    </Badge>
                                                ))}
                                            </span>
                                        )}
                                    </td>
                                    <td className="py-2 px-2">
                                        {ticket.priority && <Badge variant="yellow">{ticket.priority}</Badge>}
                                    </td>
                                    <td className="py-2 px-2">
                                        {ticket.story_points && (
                                            <span className="font-semibold text-sky-300">{ticket.story_points}</span>
                                        )}
                                    </td>
                                </tr>
                            );
                        })}
                    </tbody>
                </table>
            </div>
        </Card>
    );
};

export const CreationResults = ({ results = null, loading = false }) => {
    if (!results && !loading) return null;

    if (loading) {
        return (
            <Card>
                <div className="text-center">
                    <LoadingSpinner size="lg" />
                    <p className="text-slate-300 mt-4">Creating tickets...</p>
                </div>
            </Card>
        );
    }

    const successCount = results?.successful || 0;
    const failureCount = results?.failed || 0;
    const processingTime = results?.processing_time_seconds || 0;
    const createdResults = results?.results || [];

    return (
        <div className="space-y-4">
            <Card className="bg-gradient-to-r from-slate-900 to-slate-800 border border-white/10">
                <div className="grid grid-cols-3 gap-4 text-center">
                    <div>
                        <p className="text-slate-400 text-sm">Total Tickets</p>
                        <p className="text-3xl font-bold text-sky-300">{results?.total}</p>
                    </div>
                    <div>
                        <p className="text-slate-400 text-sm">Successful</p>
                        <p className="text-3xl font-bold text-emerald-300">{successCount}</p>
                    </div>
                    <div>
                        <p className="text-slate-400 text-sm">Failed</p>
                        <p className="text-3xl font-bold text-rose-300">{failureCount}</p>
                    </div>
                </div>
                <p className="text-center text-slate-400 text-sm mt-4">
                    ⏱️ Processing time: {formatDuration(processingTime)}
                </p>
            </Card>

            <Card>
                <h3 className="text-lg font-semibold mb-4 text-white">Creation Details</h3>
                <div className="space-y-2 max-h-96 overflow-y-auto">
                    {createdResults.map((result) => (
                        <div
                            key={`${result.ticket.title}-${result.issue_number || result.created_at}`}
                            className={`rounded border p-3 ${result.success
                                    ? "border-emerald-400/20 bg-emerald-400/10"
                                    : "border-rose-400/20 bg-rose-400/10"
                                }`}
                        >
                            <div className="flex justify-between items-start">
                                <div>
                                    <p className="font-medium text-white">{result.ticket.title}</p>
                                    {result.issue_number && (
                                        <a
                                            href={result.issue_url}
                                            target="_blank"
                                            rel="noopener noreferrer"
                                            className="text-xs text-sky-300 hover:underline"
                                        >
                                            Issue #{result.issue_number}
                                        </a>
                                    )}
                                    {result.error_message && (
                                        <p className="text-xs text-rose-300">{result.error_message}</p>
                                    )}
                                </div>
                                <Badge variant={result.success ? "green" : "red"}>
                                    {result.success ? "✓ Success" : "✗ Failed"}
                                </Badge>
                            </div>
                        </div>
                    ))}
                </div>
            </Card>
        </div>
    );
};
