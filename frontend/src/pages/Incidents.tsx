import { useNavigate } from "react-router-dom";
import { ShieldAlert } from "lucide-react";

import QueryState from "@/components/common/QueryState";
import { useIncidents } from "@/hooks/useOperations";
import { badgeStyle, formatDateTime, titleCase } from "@/utils/format";

const Incidents = () => {
    const navigate = useNavigate();
    const { data: incidents, isLoading, error } = useIncidents();

    return (
        <div className="space-y-6">
            <div className="rounded-xl border border-border bg-surface p-6 shadow-card">
                <div className="flex items-center gap-4">
                    <ShieldAlert size={34} className="text-primary" />
                    <div>
                        <h1 className="text-3xl font-bold text-text-primary">Incident Management</h1>
                        <p className="mt-2 text-text-secondary">
                            Select an incident to see the permits, equipment readings and maintenance around it.
                        </p>
                    </div>
                </div>
            </div>

            <QueryState isLoading={isLoading} error={error}>
                <div className="space-y-4">
                    {incidents?.length === 0 && (
                        <p className="rounded-xl border border-border bg-surface p-6 text-text-secondary">
                            No incidents recorded.
                        </p>
                    )}
                    {incidents?.map((incident) => (
                        <button
                            key={incident.incident_id}
                            onClick={() => navigate(`/incidents/${incident.incident_id}`)}
                            className="w-full rounded-xl border border-border bg-surface p-6 text-left shadow-card transition hover:border-primary hover:shadow-lg"
                        >
                            <div className="flex flex-wrap items-center justify-between gap-3">
                                <div>
                                    <p className="text-sm font-semibold text-text-secondary">{incident.code}</p>
                                    <h2 className="text-xl font-semibold">{incident.title}</h2>
                                    <p className="mt-1 text-sm text-text-secondary">
                                        {incident.zone_name} • {incident.team} • {formatDateTime(incident.occurred_at)}
                                    </p>
                                </div>
                                <div className="flex gap-2">
                                    <span className={`rounded-full px-3 py-1 text-sm font-semibold ${badgeStyle[incident.severity]}`}>
                                        {titleCase(incident.severity)}
                                    </span>
                                    <span className={`rounded-full px-3 py-1 text-sm font-semibold ${badgeStyle[incident.status]}`}>
                                        {titleCase(incident.status)}
                                    </span>
                                </div>
                            </div>
                        </button>
                    ))}
                </div>
            </QueryState>
        </div>
    );
};

export default Incidents;
