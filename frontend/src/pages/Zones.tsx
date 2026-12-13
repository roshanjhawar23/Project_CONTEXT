import { Map, ShieldCheck, Users, Factory, FileCheck2, AlertTriangle } from "lucide-react";

import QueryState from "@/components/common/QueryState";
import { useZones } from "@/hooks/useOperations";
import { badgeStyle, severityStyle, titleCase } from "@/utils/format";

const Zones = () => {
    const { data: zones, isLoading, error } = useZones();

    return (
        <div className="space-y-6">
            <div className="rounded-xl border border-border bg-surface p-6 shadow-card">
                <div className="flex items-center gap-4">
                    <Map size={34} className="text-primary" />
                    <div>
                        <h1 className="text-3xl font-bold text-text-primary">Zone Safety Monitoring</h1>
                        <p className="mt-2 text-text-secondary">
                            Each zone's status comes from rules over its permits, equipment readings and maintenance.
                        </p>
                    </div>
                </div>
            </div>

            <QueryState isLoading={isLoading} error={error}>
                <div className="grid gap-6 xl:grid-cols-2">
                    {zones?.map((zone) => (
                        <div key={zone.zone_id} className="rounded-xl border border-border bg-surface p-6 shadow-card">
                            <div className="mb-5 flex items-start justify-between">
                                <div>
                                    <h2 className="text-xl font-semibold">{zone.zone_name}</h2>
                                    <p className="text-sm text-text-secondary">
                                        {zone.building} • Floor {zone.floor} • {titleCase(zone.risk_level)} risk zone
                                    </p>
                                </div>
                                <span className={`rounded-full px-3 py-1 text-sm font-semibold ${badgeStyle[zone.status]}`}>
                                    {zone.status}
                                </span>
                            </div>

                            <div className="grid grid-cols-2 gap-4 text-sm sm:grid-cols-5">
                                <Stat icon={<ShieldCheck size={16} className="text-green-600" />} label="Safety" value={`${zone.safety}%`} />
                                <Stat icon={<Users size={16} className="text-blue-600" />} label="Workers" value={zone.workers} />
                                <Stat icon={<Factory size={16} className="text-primary" />} label="Machines" value={zone.machines} />
                                <Stat icon={<FileCheck2 size={16} className="text-orange-600" />} label="Active permits" value={zone.active_permits} />
                                <Stat icon={<AlertTriangle size={16} className="text-red-600" />} label="Open incidents" value={zone.open_incidents} />
                            </div>

                            {zone.findings.length > 0 && (
                                <div className="mt-6 space-y-2">
                                    {zone.findings.slice(0, 3).map((finding) => (
                                        <div key={finding.id} className={`rounded-lg border p-3 text-sm ${severityStyle[finding.severity]}`}>
                                            <span className="font-semibold">{finding.severity}:</span> {finding.title}
                                        </div>
                                    ))}
                                    {zone.findings.length > 3 && (
                                        <p className="text-xs text-text-secondary">
                                            +{zone.findings.length - 3} more finding(s)
                                        </p>
                                    )}
                                </div>
                            )}
                        </div>
                    ))}
                </div>
            </QueryState>
        </div>
    );
};

const Stat = ({ icon, label, value }: { icon: React.ReactNode; label: string; value: string | number }) => (
    <div className="rounded-lg bg-gray-50 p-3">
        <div className="mb-1 flex items-center gap-1 text-text-secondary">
            {icon}
            {label}
        </div>
        <div className="text-lg font-bold">{value}</div>
    </div>
);

export default Zones;
