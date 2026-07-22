import { useNavigate } from "react-router-dom";
import {
    AlertTriangle,
    CheckCircle2,
    Clock3,
    ShieldAlert,
    Users
} from "lucide-react";

interface Incident {
    id: string;
    title: string;
    location: string;
    severity: "Low" | "Medium" | "High";
    status: "Open" | "Investigating" | "Resolved";
    assignedTeam: string;
    reportedAt: string;
}

const incidents: Incident[] = [
    {
        id: "INC-1024",
        title: "Boiler Temperature Exceeded",
        location: "Boiler Section",
        severity: "High",
        status: "Open",
        assignedTeam: "Safety Team A",
        reportedAt: "22 Jul 2026 • 10:32 AM"
    },
    {
        id: "INC-1025",
        title: "Packaging Conveyor Fault",
        location: "Packaging Unit",
        severity: "Medium",
        status: "Investigating",
        assignedTeam: "Maintenance Team",
        reportedAt: "22 Jul 2026 • 09:18 AM"
    },
    {
        id: "INC-1026",
        title: "PPE Compliance Warning",
        location: "Warehouse",
        severity: "Low",
        status: "Resolved",
        assignedTeam: "Operations",
        reportedAt: "21 Jul 2026 • 05:41 PM"
    }
];

const severityStyles = {
    Low: "bg-green-100 text-green-700",
    Medium: "bg-yellow-100 text-yellow-700",
    High: "bg-red-100 text-red-700"
};

const statusIcons = {
    Open: <AlertTriangle size={18} className="text-red-600" />,
    Investigating: <Clock3 size={18} className="text-yellow-600" />,
    Resolved: <CheckCircle2 size={18} className="text-green-600" />
};

const Incidents = () => {
    const navigate = useNavigate();

    return (
        <div className="space-y-6">

            {/* Header */}

            <div className="rounded-xl border border-border bg-surface p-6 shadow-card">

                <div className="flex items-center gap-4">

                    <ShieldAlert
                        size={34}
                        className="text-red-600"
                    />

                    <div>

                        <h1 className="text-3xl font-bold text-text-primary">
                            Incident Management
                        </h1>

                        <p className="mt-2 text-text-secondary">
                            Track active incidents, investigations and AI recommendations.
                        </p>

                    </div>

                </div>

            </div>

            {/* Incident Cards */}

            <div className="space-y-5">

                {incidents.map((incident) => (

                    <div
                        key={incident.id}
                        onClick={() => navigate(`/incidents/${incident.id}`)}
                        className="cursor-pointer rounded-xl border border-border bg-surface p-6 shadow-card transition-all duration-300 hover:-translate-y-1 hover:border-blue-500 hover:shadow-xl"
                    >

                        <div className="flex flex-col gap-4 lg:flex-row lg:items-center lg:justify-between">

                            <div>

                                <h2 className="text-xl font-semibold text-text-primary">
                                    {incident.title}
                                </h2>

                                <p className="mt-1 text-text-secondary">
                                    {incident.id} • {incident.location}
                                </p>

                            </div>

                            <div className="flex items-center gap-3">

                                <span
                                    className={`rounded-full px-3 py-1 text-sm font-semibold ${severityStyles[incident.severity]}`}
                                >
                                    {incident.severity}
                                </span>

                                <div className="flex items-center gap-2">

                                    {statusIcons[incident.status]}

                                    <span className="font-medium">
                                        {incident.status}
                                    </span>

                                </div>

                            </div>

                        </div>

                        <div className="mt-6 grid gap-4 md:grid-cols-2">

                            <div className="rounded-lg bg-slate-50 p-4">

                                <div className="mb-2 flex items-center gap-2">

                                    <Users
                                        size={18}
                                        className="text-primary"
                                    />

                                    <span className="font-semibold">
                                        Assigned Team
                                    </span>

                                </div>

                                <p>{incident.assignedTeam}</p>

                            </div>

                            <div className="rounded-lg bg-slate-50 p-4">

                                <div className="mb-2 flex items-center gap-2">

                                    <Clock3
                                        size={18}
                                        className="text-orange-600"
                                    />

                                    <span className="font-semibold">
                                        Reported
                                    </span>

                                </div>

                                <p>{incident.reportedAt}</p>

                            </div>

                        </div>

                        {/* AI Recommendation */}

                        <div className="mt-6 rounded-lg border border-blue-200 bg-blue-50 p-4">

                            <h3 className="font-semibold text-blue-700">
                                AI Recommendation
                            </h3>

                            <p className="mt-2 text-sm leading-6 text-blue-700">

                                Review operational context, verify permit
                                conflicts, inspect affected equipment,
                                confirm worker safety before closing
                                the incident.

                            </p>

                        </div>

                    </div>

                ))}

            </div>

        </div>
    );
};

export default Incidents;