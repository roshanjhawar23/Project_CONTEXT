import type { ReactNode } from "react";
import { AlertTriangle } from "lucide-react";

import LoadingSpinner from "@/components/common/LoadingSpinner";

interface QueryStateProps {
    isLoading: boolean;
    error: unknown;
    children: ReactNode;
}

/** Shows a spinner while loading and a readable message if the API is unreachable. */
const QueryState = ({ isLoading, error, children }: QueryStateProps) => {
    if (isLoading) {
        return <LoadingSpinner text="Loading data..." />;
    }

    if (error) {
        return (
            <div className="flex items-center gap-3 rounded-xl border border-red-200 bg-red-50 p-6 text-red-700">
                <AlertTriangle size={22} />
                <p>
                    Could not reach the API. Make sure the backend is running on
                    port 8000 (see the README), then refresh.
                </p>
            </div>
        );
    }

    return <>{children}</>;
};

export default QueryState;
