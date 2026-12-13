import { useState } from "react";
import { BrainCircuit } from "lucide-react";

import QueryState from "@/components/common/QueryState";
import { useZoneContext, useZones } from "@/hooks/useOperations";
import { badgeStyle, severityStyle, titleCase } from "@/utils/format";

const ContextExplorer = () => {
    const zonesQuery = useZones();
    const [selected, setSelected] = useState<number | null>(null);

    const zones = zonesQuery.data ?? [];
    const zoneId = selected ?? zones[0]?.zone_id ?? null;
    const zone = zones.find((z) => z.zone_id === zoneId);
    const context = useZoneContext(zoneId);

    return (
        <div className="space-y-6">
            <div className="rounded-xl border border-border bg-surface p-6 shadow-card">
                <div className="flex items-center gap-4">
                    <BrainCircuit size={34} className="text-primary" />
                    <div>
                        <h1 className="text-3xl font-bold text-text-primary">Context Explorer</h1>
                        <p className="mt-2 text-text-secondary">
                            Pick a zone to see everything connected to it: people, permits, incidents and the rule-based findings.
                        </p>
                    </div>
                </div>
            </div>

            <QueryState isLoading={zonesQuery.isLoading} error={zonesQuery.error}>
                <div className="flex flex-wrap gap-2">
                    {zones.map((z) => (
                        <button
                            key={z.zone_id}
                            onClick={() => setSelected(z.zone_id)}
                            className={`rounded-full border px-4 py-2 text-sm font-semibold transition ${
                                z.zone_id === zoneId
                                    ? "border-primary bg-primary text-white"
                                    : "border-border bg-surface hover:border-primary"
                            }`}
                        >
                            {z.zone_name}
                        </button>
                    ))}
                </div>

                {zone && (
                    <div className="rounded-xl border border-border bg-surface p-6 shadow-card">
                        <div className="flex items-center justify-between">
                            <h2 className="text-xl font-semibold">{zone.zone_name}</h2>
                            <span className={`rounded-full px-3 py-1 text-sm font-semibold ${badgeStyle[zone.status]}`}>
                                {zone.status}
                            </span>
                        </div>
                        <div className="mt-4 space-y-2">
                            {zone.findings.length === 0 && <p className="text-text-secondary">No findings: nothing unusual in this zone.</p>}
                            {zone.findings.map((finding) => (
                                <div key={finding.id} className={`rounded-lg border p-3 text-sm ${severityStyle[finding.severity]}`}>
                                    <span className="font-semibold">{finding.severity}:</span> {finding.title}
                                    <p className="mt-1 text-xs">{finding.description}</p>
                                </div>
                            ))}
                        </div>
                    </div>
                )}

                <QueryState isLoading={context.isLoading} error={context.error}>
                    {context.data && (
                        <div className="grid gap-6 xl:grid-cols-3">
                            <Panel title={`People (${context.data.workers.length})`}>
                                {context.data.workers.map((w) => (
                                    <li key={w.worker_id}>
                                        {w.name} <span className="text-text-secondary">• {w.designation}</span>
                                    </li>
                                ))}
                            </Panel>
                            <Panel title={`Permits (${context.data.permits.length})`}>
                                {context.data.permits.map((p) => (
                                    <li key={p.permit_id}>
                                        {p.permit_number} <span className="text-text-secondary">• {titleCase(p.permit_type)} • {titleCase(p.status)}</span>
                                    </li>
                                ))}
                            </Panel>
                            <Panel title={`Incidents (${context.data.incidents.length})`}>
                                {context.data.incidents.map((i) => (
                                    <li key={i.incident_id}>
                                        {i.title} <span className="text-text-secondary">• {titleCase(i.severity)}</span>
                                    </li>
                                ))}
                            </Panel>
                        </div>
                    )}
                </QueryState>
            </QueryState>
        </div>
    );
};

const Panel = ({ title, children }: { title: string; children: React.ReactNode }) => (
    <div className="rounded-xl border border-border bg-surface p-6 shadow-card">
        <h3 className="mb-3 font-semibold">{title}</h3>
        <ul className="space-y-2 text-sm">{children}</ul>
    </div>
);

export default ContextExplorer;
