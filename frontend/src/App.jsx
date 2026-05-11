import React from "react";
import { Navbar } from "./components/UI";
import Dashboard from "./pages/Dashboard";
import "./App.css";

function App() {
    return (
        <div className="App">
            <Navbar />
            <main>
                <Dashboard />
            </main>
        </div>
    );
}

export default App;
