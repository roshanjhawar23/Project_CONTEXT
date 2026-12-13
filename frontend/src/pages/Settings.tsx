import { useQuery } from "@tanstack/react-query";
import { Settings as SettingsIcon } from "lucide-react";

import axiosInstance from "@/api/axios";
import QueryState from "@/components/common/QueryState";

interface HealthResponse {
    status: string;
    application?: string;
    version?: string;
}

const Settings = () => {
    const apiUrl = axiosInstance.defaults.baseURL ?? "";
    const { data, isLoading, error } = useQuery({
        queryKey: ["api-health"],
        queryFn: async () => (await axiosInstance.get<HealthResponse>("/health")).data
    });

    return (
        <div className="space-y-6">
            <div className="rounded-xl border border-border bg-surface p-6 shadow-card">
                <div className="flex items-center gap-4">
                    <SettingsIcon size={34} className="text-primary" />
                    <div>
                        <h1 className="text-3xl font-bold text-text-primary">System</h1>
                        <p className="mt-2 text-text-secondary">Connection details for this installation.</p>
                    </div>
                </div>
            </div>

            <QueryState isLoading={isLoading} error={error}>
                <div className="rounded-xl border border-border bg-surface p-6 shadow-card">
                    <dl className="space-y-3">
                        <Row label="API address" value={apiUrl} />
                        <Row label="API status" value={data?.status ?? "unknown"} />
                        {data?.application && <Row label="Application" value={data.application} />}
                        {data?.version && <Row label="Version" value={data.version} />}
                    </dl>
                </div>
            </QueryState>

            <div className="rounded-xl border border-border bg-surface p-6 text-sm text-text-secondary shadow-card">
                Editable settings, user accounts and sign-in are not built yet. To point the interface at a different
                API, set <code>VITE_API_BASE_URL</code> in <code>frontend/.env</code>.
            </div>
        </div>
    );
};

const Row = ({ label, value }: { label: string; value: string }) => (
    <div className="flex justify-between border-b border-gray-100 pb-2">
        <dt className="text-text-secondary">{label}</dt>
        <dd className="font-medium">{value}</dd>
    </div>
);

export default Settings;
