import { Link, useParams } from "react-router-dom";
import { ArrowLeft, Clock3, FileCheck2, Thermometer, Users, Wrench } from "lucide-react";

import QueryState from "@/components/common/QueryState";
import { useInvestigation } from "@/hooks/useOperations";
import { badgeStyle, formatDateTime, severityStyle, titleCase } from "@/utils/format";

const kindStyle = {
    incident: "bg-red-500",
    permit: "bg-orange-500",
    maintenance: "bg-blue-500"
};

const IncidentInvestigation = () => {
    const { incidentId } = useParams();
    const id = Number((incidentId ?? "").replace(/\D/g, ""));
    const { data, isLoading, error } = useInvestigation(id);

    return (
        <div className="space-y-6">
            <Link to="/incidents" className="inline-flex items-center gap-2 text-sm text-primary hover:underline">
                <ArrowLeft size={16} /> All incidents
            </Link>

            <QueryState isLoading={isLoading} error={error}>
                {data && (
                    <>
                        <div className="rounded-xl border border-border bg-surface p-6 shadow-card">
                            <div className="flex flex-wrap items-start justify-between gap-4">
                                <div>
                                    <p className="text-sm font-semibold text-text-secondary">{data.incident.code}</p>
                                    <h1 className="text-3xl font-bold">{data.incident.title}</h1>
                                    <p className="mt-2 text-text-secondary">{data.incident.description}</p>
                                    <p className="mt-2 text-sm text-text-secondary">
                                        {data.zone.zone_name} • reported by {data.reported_by.name} ({data.reported_by.designation}) •{" "}
                                        {formatDateTime(data.incident.occurred_at)}
                                    </p>
                                </div>
                                <div className="flex gap-2">
                                    <span className={`rounded-full px-4 py-1.5 font-semibold ${badgeStyle[data.incident.severity]}`}>
                                        {titleCase(data.incident.severity)}
                                    </span>
                                    <span className={`rounded-full px-4 py-1.5 font-semibold ${badgeStyle[data.incident.status]}`}>
                                        {titleCase(data.incident.status)}
                                    </span>
                                </div>
                            </div>
                            <p className="mt-5 rounded-lg bg-blue-50 p-4 text-blue-900">{data.summary}</p>
                        </div>

                        <Section title="What the context shows">
                            {data.findings.length === 0 && (
                                <p className="text-text-secondary">No correlated risk factors found in this zone.</p>
                            )}
                            <div className="grid gap-4 lg:grid-cols-2">
                                {data.findings.map((finding) => (
                                    <div key={finding.id} className={`rounded-lg border p-4 ${severityStyle[finding.severity]}`}>
                                        <p className="text-xs font-bold uppercase tracking-wide">{finding.severity}</p>
                                        <p className="mt-1 font-semibold">{finding.title}</p>
                                        <p className="mt-1 text-sm">{finding.description}</p>
                                        <ul className="mt-2 list-disc pl-5 text-xs">
                                            {finding.evidence.map((line) => (
                                                <li key={line}>{line}</li>
                                            ))}
                                        </ul>
                                    </div>
                                ))}
                            </div>
                        </Section>

                        <div className="grid gap-6 xl:grid-cols-2">
                            <Section title="Equipment in the zone" icon={<Thermometer size={20} />}>
                                <div className="space-y-4">
                                    {data.machines.map((machine) => (
                                        <div key={machine.machine_id}>
                                            <p className="font-semibold">
                                                {machine.machine_code} <span className="font-normal text-text-secondary">{machine.name}</span>
                                            </p>
                                            <ul className="mt-1 space-y-1 text-sm">
                                                {machine.sensors.map((sensor) => (
                                                    <li key={sensor.type} className="flex justify-between">
                                                        <span className="text-text-secondary">{sensor.type}</span>
                                                        <span className={sensor.over_limit ? "font-semibold text-red-600" : ""}>
                                                            {sensor.reading} {sensor.unit}
                                                            {sensor.limit !== null && ` (limit ${sensor.limit})`}
                                                        </span>
                                                    </li>
                                                ))}
                                            </ul>
                                        </div>
                                    ))}
                                </div>
                            </Section>

                            <Section title="Permits in the zone" icon={<FileCheck2 size={20} />}>
                                <div className="space-y-3">
                                    {data.permits.map((permit) => (
                                        <div key={permit.permit_id} className="rounded-lg bg-gray-50 p-3 text-sm">
                                            <div className="flex justify-between">
                                                <span className="font-semibold">
                                                    {permit.permit_number} • {titleCase(permit.permit_type)}
                                                </span>
                                                <span className={`rounded-full px-2 py-0.5 text-xs font-semibold ${badgeStyle[permit.status] ?? "bg-gray-100"}`}>
                                                    {titleCase(permit.status)}
                                                </span>
                                            </div>
                                            <p className="mt-1 text-text-secondary">{permit.description}</p>
                                        </div>
                                    ))}
                                </div>
                            </Section>
                        </div>

                        <Section title="People in the zone" icon={<Users size={20} />}>
                            <div className="flex flex-wrap gap-2">
                                {data.workers_in_zone.map((worker) => (
                                    <span key={worker.worker_id} className="rounded-full bg-gray-100 px-3 py-1 text-sm">
                                        {worker.name} <span className="text-text-secondary">• {worker.designation}</span>
                                    </span>
                                ))}
                            </div>
                        </Section>

                        <Section title="Timeline" icon={<Clock3 size={20} />}>
                            <ol className="space-y-4 border-l-2 border-gray-200 pl-5">
                                {data.timeline.map((event, index) => (
                                    <li key={index} className="relative">
                                        <span className={`absolute -left-[27px] top-1.5 h-3 w-3 rounded-full ${kindStyle[event.kind]}`} />
                                        <p className="text-xs text-text-secondary">{formatDateTime(event.time)}</p>
                                        <p className="flex items-center gap-2 font-semibold">
                                            {event.kind === "maintenance" && <Wrench size={14} />}
                                            {event.title}
                                        </p>
                                        <p className="text-sm text-text-secondary">{event.detail}</p>
                                    </li>
                                ))}
                            </ol>
                        </Section>
                    </>
                )}
            </QueryState>
        </div>
    );
};

const Section = ({ title, icon, children }: { title: string; icon?: React.ReactNode; children: React.ReactNode }) => (
    <div className="rounded-xl border border-border bg-surface p-6 shadow-card">
        <h2 className="mb-4 flex items-center gap-2 text-xl font-semibold">
            {icon}
            {title}
        </h2>
        {children}
    </div>
);

export default IncidentInvestigation;
