import {
    Factory,
    MapPinned,
    ShieldAlert,
    Thermometer,
    Users,
    Wind
} from "lucide-react";

interface Zone {
    id: string;
    name: string;
    workers: number;
    machines: number;
    temperature: number;
    airQuality: string;
    risk: "Low" | "Medium" | "High";
}

const zones: Zone[] = [
    {
        id: "Z-01",
        name: "Assembly",
        workers: 32,
        machines: 18,
        temperature: 27,
        airQuality: "Good",
        risk: "Low"
    },
    {
        id: "Z-02",
        name: "Packaging",
        workers: 24,
        machines: 12,
        temperature: 29,
        airQuality: "Good",
        risk: "Medium"
    },
    {
        id: "Z-03",
        name: "Utilities",
        workers: 8,
        machines: 6,
        temperature: 41,
        airQuality: "Moderate",
        risk: "High"
    }
];

const riskStyles = {
    Low: "bg-green-100 text-green-700",
    Medium: "bg-yellow-100 text-yellow-700",
    High: "bg-red-100 text-red-700"
};

const Zones = () => {
    return (
        <div className="space-y-6">

            {/* Header */}

            <div className="rounded-xl border border-border bg-surface p-6 shadow-card">

                <div className="flex items-center gap-4">

                    <MapPinned
                        size={34}
                        className="text-primary"
                    />

                    <div>

                        <h1 className="text-3xl font-bold text-text-primary">
                            Plant Zones
                        </h1>

                        <p className="mt-2 text-text-secondary">
                            Monitor occupancy, environmental conditions and operational risk across production zones.
                        </p>

                    </div>

                </div>

            </div>

            {/* Zone Cards */}

            <div className="grid gap-6 lg:grid-cols-2 xl:grid-cols-3">

                {zones.map((zone) => (

                    <div
                        key={zone.id}
                        className="rounded-xl border border-border bg-surface p-6 shadow-card"
                    >

                        <div className="mb-5 flex items-center justify-between">

                            <div>

                                <h2 className="text-xl font-semibold">
                                    {zone.name}
                                </h2>

                                <p className="text-sm text-text-secondary">
                                    {zone.id}
                                </p>

                            </div>

                            <span
                                className={`rounded-full px-3 py-1 text-sm font-semibold ${riskStyles[zone.risk]}`}
                            >
                                {zone.risk} Risk
                            </span>

                        </div>

                        <div className="space-y-4">

                            <div className="flex items-center justify-between">

                                <div className="flex items-center gap-2">

                                    <Users
                                        size={18}
                                        className="text-blue-600"
                                    />

                                    Workers

                                </div>

                                <strong>{zone.workers}</strong>

                            </div>

                            <div className="flex items-center justify-between">

                                <div className="flex items-center gap-2">

                                    <Factory
                                        size={18}
                                        className="text-green-600"
                                    />

                                    Machines

                                </div>

                                <strong>{zone.machines}</strong>

                            </div>

                            <div className="flex items-center justify-between">

                                <div className="flex items-center gap-2">

                                    <Thermometer
                                        size={18}
                                        className="text-orange-600"
                                    />

                                    Temperature

                                </div>

                                <strong>{zone.temperature}°C</strong>

                            </div>

                            <div className="flex items-center justify-between">

                                <div className="flex items-center gap-2">

                                    <Wind
                                        size={18}
                                        className="text-cyan-600"
                                    />

                                    Air Quality

                                </div>

                                <strong>{zone.airQuality}</strong>

                            </div>

                        </div>

                        {zone.risk === "High" && (

                            <div className="mt-6 rounded-lg border border-red-200 bg-red-50 p-4">

                                <div className="flex items-center gap-2">

                                    <ShieldAlert
                                        className="text-red-600"
                                        size={20}
                                    />

                                    <span className="font-semibold text-red-700">
                                        AI Recommendation
                                    </span>

                                </div>

                                <p className="mt-2 text-sm leading-6 text-red-700">

                                    Elevated temperature detected. Restrict
                                    non-essential personnel until environmental
                                    conditions return to normal.

                                </p>

                            </div>

                        )}

                    </div>

                ))}

            </div>

        </div>
    );
};

export default Zones;