/* eslint-disable react/prop-types, react/no-unescaped-entities */
import React from "react";

export const Navbar = () => {
    return (
        <nav className="border-b border-white/10 bg-slate-950/90 text-white shadow-2xl shadow-slate-950/40 backdrop-blur-xl">
            <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                <div className="flex justify-between items-center h-16">
                    <div className="flex items-center space-x-3">
                        <div className="w-8 h-8 rounded-lg bg-gradient-to-br from-sky-400 to-cyan-300 flex items-center justify-center text-slate-950 font-black">
                            GT
                        </div>
                        <div>
                            <h1 className="text-xl font-bold tracking-tight">GitHub Ticket Automation</h1>
                            <p className="text-xs text-slate-400">Ticket-Management</p>
                        </div>
                    </div>
                    <div className="flex items-center space-x-4">
                        <a href="/" className="text-slate-300 hover:text-white transition">
                            Dashboard
                        </a>
                        <a
                            href="https://github.com/diyachheble/Ticket-Management"
                            target="_blank"
                            rel="noopener noreferrer"
                            className="text-slate-300 hover:text-white transition"
                        >
                            GitHub Repo
                        </a>
                    </div>
                </div>
            </div>
        </nav>
    );
};

export const LoadingSpinner = ({ size = "md" }) => {
    const sizeClasses = {
        sm: "w-4 h-4",
        md: "w-8 h-8",
        lg: "w-12 h-12",
    };

    return (
        <div className="flex items-center justify-center">
            <div className={`${sizeClasses[size]} animate-spin`}>
                <div className="w-full h-full border-4 border-slate-700 border-t-sky-400 rounded-full"></div>
            </div>
        </div>
    );
};

export const Card = React.forwardRef(({ children, className = "", ...props }, ref) => {
    return (
        <div ref={ref} className={`rounded-2xl border border-white/10 bg-white/5 p-6 shadow-xl shadow-slate-950/30 backdrop-blur ${className}`} {...props}>
            {children}
        </div>
    );
});

export const ProgressBar = ({ progress, label = "" }) => {
    return (
        <div className="w-full">
            {label && <p className="text-sm font-medium text-slate-300 mb-2">{label}</p>}
            <div className="w-full bg-slate-800 rounded-full h-2 overflow-hidden">
                <div
                    className="bg-gradient-to-r from-sky-400 to-cyan-300 h-full transition-all duration-300"
                    style={{ width: `${Math.min(progress, 100)}%` }}
                ></div>
            </div>
            <p className="text-xs text-slate-400 mt-1">{progress.toFixed(0)}%</p>
        </div>
    );
};

export const Badge = ({ children, variant = "blue", className = "" }) => {
    const variantClasses = {
        blue: "bg-sky-400/15 text-sky-200 border border-sky-400/20",
        green: "bg-emerald-400/15 text-emerald-200 border border-emerald-400/20",
        red: "bg-rose-400/15 text-rose-200 border border-rose-400/20",
        yellow: "bg-amber-400/15 text-amber-200 border border-amber-400/20",
        gray: "bg-slate-700/50 text-slate-200 border border-white/10",
    };

    return (
        <span className={`inline-block px-3 py-1 rounded-full text-xs font-medium ${variantClasses[variant]} ${className}`}>
            {children}
        </span>
    );
};

export const Button = ({
    children,
    onClick,
    variant = "primary",
    size = "md",
    disabled = false,
    className = "",
    ...props
}) => {
    const variantClasses = {
        primary: "bg-sky-500 hover:bg-sky-400 text-slate-950 shadow-lg shadow-sky-500/20",
        secondary: "bg-slate-800 hover:bg-slate-700 text-white border border-white/10",
        success: "bg-emerald-500 hover:bg-emerald-400 text-slate-950 shadow-lg shadow-emerald-500/20",
        danger: "bg-rose-500 hover:bg-rose-400 text-slate-950 shadow-lg shadow-rose-500/20",
    };

    const sizeClasses = {
        sm: "px-3 py-1 text-sm",
        md: "px-4 py-2 text-base",
        lg: "px-6 py-3 text-lg",
    };

    return (
        <button
            onClick={onClick}
            disabled={disabled}
            className={`rounded-xl font-medium transition-all duration-200 ${variantClasses[variant]} ${sizeClasses[size]} ${disabled ? "opacity-50 cursor-not-allowed" : ""
                } ${className}`}
            {...props}
        >
            {children}
        </button>
    );
};

export const Alert = ({ type = "info", title = "", message = "", onClose = null }) => {
    const typeClasses = {
        success: "bg-emerald-400/10 border-emerald-400/20 text-emerald-200",
        error: "bg-rose-400/10 border-rose-400/20 text-rose-200",
        warning: "bg-amber-400/10 border-amber-400/20 text-amber-200",
        info: "bg-sky-400/10 border-sky-400/20 text-sky-200",
    };

    return (
        <div className={`border-l-4 p-4 rounded-2xl ${typeClasses[type]}`}>
            <div className="flex justify-between items-start">
                <div>
                    {title && <h3 className="font-bold mb-1">{title}</h3>}
                    {message && <p className="text-sm">{message}</p>}
                </div>
                {onClose && (
                    <button onClick={onClose} className="text-lg font-bold opacity-70 hover:opacity-100">
                        ×
                    </button>
                )}
            </div>
        </div>
    );
};
