import React from "react";
import ReactDOM from "react-dom/client";
import { BrowserRouter } from "react-router-dom";

import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import { Toaster } from "react-hot-toast";

import App from "./App";

import "./styles/globals.css";

/* ===========================================================
   React Query Configuration
=========================================================== */

const queryClient = new QueryClient({
    defaultOptions: {
        queries: {
            retry: 1,
            refetchOnWindowFocus: false,
            staleTime: 1000 * 60 * 5
        },
        mutations: {
            retry: 1
        }
    }
});

/* ===========================================================
   Application
=========================================================== */

ReactDOM.createRoot(
    document.getElementById("root") as HTMLElement
).render(
    <React.StrictMode>
        <QueryClientProvider client={queryClient}>
            <BrowserRouter>
                <App />

                <Toaster
                    position="top-right"
                    toastOptions={{
                        duration: 4000,
                        style: {
                            borderRadius: "8px",
                            fontSize: "14px"
                        }
                    }}
                />
            </BrowserRouter>
        </QueryClientProvider>
    </React.StrictMode>
);