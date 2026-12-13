import { Activity, AlertTriangle, Clock3, Factory, Wrench } from "lucide-react";

import QueryState from "@/components/common/QueryState";
import { useMachines } from "@/hooks/useOperations";
import { badgeStyle, formatDate, titleCase } from "@/utils/format";

const Machines = () => {
    const { data: machines, isLoading, error } = useMachines();

    return (
        <div className="space-y-6">
            <div className="rounded-xl border border-border bg-surface p-6 shadow-card">
                <div className="flex items-center gap-4">
                    <Factory size={34} className="text-primary" />
                    <div>
                        <h1 className="text-3xl font-bold text-text-primary">Machine Monitoring</h1>
                        <p className="mt-2 text-text-secondary">
                            Status, sensor readings against their limits, and maintenance state for each machine.
                        </p>
                    </div>
                </div>
            </div>

            <QueryState isLoading={isLoading} error={error}>
                <div className="grid gap-6 xl:grid-cols-2">
                    {machines?.map((machine) => (
                        <div key={machine.machine_id} className="rounded-xl border border-border bg-surface p-6 shadow-card">
                            <div className="mb-5 flex items-center justify-between">
                                <div>
                                    <h2 className="text-xl font-semibold">{machine.name}</h2>
                                    <p className="text-sm text-text-secondary">
                                        {machine.machine_code} • {machine.zone_name} • {machine.manufacturer}
                                    </p>
                                </div>
                                <span className={`rounded-full px-3 py-1 text-sm font-semibold ${badgeStyle[machine.status]}`}>
                                    {titleCase(machine.status)}
                                </span>
                            </div>

                            <div className="space-y-4">
                                <div className="flex items-center justify-between">
                                    <div className="flex items-center gap-2">
                                        <Activity size={18} className="text-green-600" />
                                        Health score
                                    </div>
                                    <span className="font-semibold">{machine.health}%</span>
                                </div>

                                <div className="space-y-2 rounded-lg bg-gray-50 p-3">
                                    {machine.sensors.map((sensor) => (
                                        <div key={sensor.type} className="flex items-center justify-between text-sm">
                                            <span className="text-text-secondary">{sensor.type}</span>
                                            <span
                                                className={
                                                    sensor.over_limit
                                                        ? "font-semibold text-red-600"
                                                        : sensor.status !== "ACTIVE"
                                                          ? "text-gray-400"
                                                          : "font-medium"
                                                }
                                            >
                                                {sensor.status !== "ACTIVE"
                                                    ? titleCase(sensor.status)
                                                    : `${sensor.reading} ${sensor.unit}`}
                                                {sensor.limit !== null && (
                                                    <span className="ml-2 text-xs font-normal text-text-secondary">
                                                        limit {sensor.limit}
                                                    </span>
                                                )}
                                            </span>
                                        </div>
                                    ))}
                                </div>

                                <div className="flex items-center justify-between">
                                    <div className="flex items-center gap-2">
                                        <Clock3 size={18} className="text-orange-600" />
                                        Last service
                                    </div>
                                    <span>{formatDate(machine.last_service)}</span>
                                </div>

                                <div className="flex items-center justify-between">
                                    <div className="flex items-center gap-2">
                                        <Wrench size={18} className="text-blue-600" />
                                        Next service
                                    </div>
                                    <span className={machine.service_overdue ? "font-semibold text-red-600" : ""}>
                                        {formatDate(machine.next_service)}
                                        {machine.service_overdue && " (overdue)"}
                                    </span>
                                </div>
                            </div>

                            {machine.health < 70 && (
                                <div className="mt-6 flex items-center gap-3 rounded-lg border border-red-200 bg-red-50 p-4">
                                    <AlertTriangle className="text-red-600" size={20} />
                                    <p className="text-sm text-red-700">
                                        Health is low: check sensor readings above their limits
                                        {machine.overdue_maintenance > 0 && " and the overdue maintenance task"}
                                        {machine.overdue_maintenance === 0 && machine.service_overdue && " and the missed service date"}.
                                    </p>
                                </div>
                            )}
                        </div>
                    ))}
                </div>
            </QueryState>
        </div>
    );
};

export default Machines;
