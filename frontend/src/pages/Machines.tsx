import {
    Activity,
    AlertTriangle,
    Clock3,
    Factory,
    Gauge,
    Wrench
} from "lucide-react";

interface Machine {
    id: string;
    name: string;
    zone: string;
    status: "Running" | "Maintenance" | "Stopped";
    utilization: number;
    health: number;
}

const machines: Machine[] = [
    {
        id: "M-201",
        name: "CNC Machine",
        zone: "Assembly",
        status: "Running",
        utilization: 91,
        health: 98
    },
    {
        id: "M-202",
        name: "Packaging Conveyor",
        zone: "Packaging",
        status: "Maintenance",
        utilization: 64,
        health: 79
    },
    {
        id: "M-203",
        name: "Industrial Boiler",
        zone: "Utilities",
        status: "Stopped",
        utilization: 0,
        health: 52
    },
    {
        id: "M-204",
        name: "Robotic Arm",
        zone: "Assembly",
        status: "Running",
        utilization: 95,
        health: 96
    }
];

const statusColor = {
    Running: "bg-green-100 text-green-700",
    Maintenance: "bg-yellow-100 text-yellow-700",
    Stopped: "bg-red-100 text-red-700"
};

const Machines = () => {
    return (
        <div className="space-y-6">

            {/* Header */}

            <div className="rounded-xl border border-border bg-surface p-6 shadow-card">

                <div className="flex items-center gap-4">

                    <Factory
                        size={34}
                        className="text-primary"
                    />

                    <div>

                        <h1 className="text-3xl font-bold text-text-primary">
                            Machine Monitoring
                        </h1>

                        <p className="mt-2 text-text-secondary">
                            Live operational status of industrial assets.
                        </p>

                    </div>

                </div>

            </div>

            {/* Machine Cards */}

            <div className="grid gap-6 xl:grid-cols-2">

                {machines.map((machine) => (

                    <div
                        key={machine.id}
                        className="rounded-xl border border-border bg-surface p-6 shadow-card"
                    >

                        <div className="mb-5 flex items-center justify-between">

                            <div>

                                <h2 className="text-xl font-semibold">
                                    {machine.name}
                                </h2>

                                <p className="text-sm text-text-secondary">
                                    {machine.id} • {machine.zone}
                                </p>

                            </div>

                            <span
                                className={`rounded-full px-3 py-1 text-sm font-semibold ${statusColor[machine.status]}`}
                            >
                                {machine.status}
                            </span>

                        </div>

                        <div className="space-y-4">

                            <div className="flex items-center justify-between">

                                <div className="flex items-center gap-2">

                                    <Gauge
                                        size={18}
                                        className="text-primary"
                                    />

                                    Utilization

                                </div>

                                <span className="font-semibold">
                                    {machine.utilization}%
                                </span>

                            </div>

                            <div className="flex items-center justify-between">

                                <div className="flex items-center gap-2">

                                    <Activity
                                        size={18}
                                        className="text-green-600"
                                    />

                                    Health Score

                                </div>

                                <span className="font-semibold">
                                    {machine.health}%
                                </span>

                            </div>

                            <div className="flex items-center justify-between">

                                <div className="flex items-center gap-2">

                                    <Clock3
                                        size={18}
                                        className="text-orange-600"
                                    />

                                    Last Maintenance

                                </div>

                                <span>
                                    18 Jul 2026
                                </span>

                            </div>

                            <div className="flex items-center justify-between">

                                <div className="flex items-center gap-2">

                                    <Wrench
                                        size={18}
                                        className="text-blue-600"
                                    />

                                    Next Service

                                </div>

                                <span>
                                    25 Jul 2026
                                </span>

                            </div>

                        </div>

                        {machine.health < 70 && (

                            <div className="mt-6 flex items-center gap-3 rounded-lg border border-red-200 bg-red-50 p-4">

                                <AlertTriangle
                                    className="text-red-600"
                                    size={20}
                                />

                                <p className="text-sm text-red-700">

                                    AI recommends immediate inspection
                                    before restarting this machine.

                                </p>

                            </div>

                        )}

                    </div>

                ))}

            </div>

        </div>
    );
};

export default Machines;