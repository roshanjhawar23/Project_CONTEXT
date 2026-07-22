import {
    AlertTriangle,
    CheckCircle2,
    Clock3
} from "lucide-react";

interface Incident {
    id: string;
    severity: "Low" | "Medium" | "High";
    location: string;
    status: "Open" | "Investigating" | "Resolved";
    timestamp: string;
    assignedTeam: string;
}

interface RecentIncidentsTableProps {
    incidents: Incident[];
}

const severityStyles = {
    Low: "bg-green-100 text-green-700",
    Medium: "bg-yellow-100 text-yellow-700",
    High: "bg-red-100 text-red-700"
};

const statusIcons = {
    Open: <AlertTriangle size={16} className="text-red-600" />,
    Investigating: <Clock3 size={16} className="text-yellow-600" />,
    Resolved: <CheckCircle2 size={16} className="text-green-600" />
};

const RecentIncidentsTable = ({
    incidents
}: RecentIncidentsTableProps) => {
    return (
        <div className="rounded-2xl border border-slate-200 bg-white shadow-lg overflow-hidden hover:shadow-2xl transition-all duration-300">

            <div className="border-b border-slate-200 px-6 py-5 bg-gradient-to-r from-slate-50 to-white">

                <h2 className="text-2xl font-bold text-slate-900">
                    Recent Incidents
                </h2>

                <p className="mt-2 text-sm text-gray-500">
                    Latest operational incidents across the plant.
                </p>

            </div>

            <div className="overflow-x-auto">
<div className="px-6 py-4 flex flex-wrap gap-3">

    <span className="rounded-full bg-red-100 px-4 py-2 text-sm font-semibold text-red-700">
        High Risk: {incidents.filter(i => i.severity === "High").length}
    </span>

    <span className="rounded-full bg-yellow-100 px-4 py-2 text-sm font-semibold text-yellow-700">
        Investigating: {incidents.filter(i => i.status === "Investigating").length}
    </span>

    <span className="rounded-full bg-green-100 px-4 py-2 text-sm font-semibold text-green-700">
        Resolved: {incidents.filter(i => i.status === "Resolved").length}
    </span>

</div>
                <table className="min-w-full">

                    <thead className="bg-slate-100">

                        <tr>

                            <th className="px-6 py-4 text-left text-sm font-semibold text-text-primary">
                                Incident ID
                            </th>

                            <th className="px-6 py-4 text-left text-sm font-semibold text-text-primary">
                                Severity
                            </th>

                            <th className="px-6 py-4 text-left text-sm font-semibold text-text-primary">
                                Location
                            </th>

                            <th className="px-6 py-4 text-left text-sm font-semibold text-text-primary">
                                Status
                            </th>

                            <th className="px-6 py-4 text-left text-sm font-semibold text-text-primary">
                                Timestamp
                            </th>

                            <th className="px-6 py-4 text-left text-sm font-semibold text-text-primary">
                                Assigned Team
                            </th>

                        </tr>

                    </thead>

                    <tbody>

                        {incidents.map((incident) => (

                            <tr
                                key={incident.id}
                                className="border-t border-slate-200 hover:bg-blue-50 transition-all duration-200"
                            >

                                <td className="px-6 py-4">

    <span className="rounded-lg bg-slate-900 px-3 py-1 text-sm font-semibold text-white">
        {incident.id}
    </span>

</td>

                                <td className="px-6 py-4">

                                    <span
                                        className={`rounded-full px-3 py-1 text-xs font-semibold ${severityStyles[incident.severity]}`}
                                    >
                                        {incident.severity}
                                    </span>

                                </td>

                                <td className="px-6 py-4 text-text-secondary">
                                    {incident.location}
                                </td>

                                <td className="px-6 py-4">

                                    <div className="flex items-center gap-2">

                                        {statusIcons[incident.status]}

                                       <span className="font-medium text-slate-800">
    {incident.status}
</span>

                                    </div>

                                </td>

                                <td className="px-6 py-4 text-text-secondary">
                                    {incident.timestamp}
                                </td>

                                <td className="px-6 py-4 text-text-secondary">
                                    {incident.assignedTeam}
                                </td>

                            </tr>

                        ))}

                    </tbody>

                </table>

            </div>
<div className="border-t border-slate-200 px-6 py-4 flex justify-between">

    <span className="text-sm text-gray-500">
        Total Incidents
    </span>

    <span className="font-bold text-slate-900">
        {incidents.length}
    </span>

</div>
        </div>
    );
};

export default RecentIncidentsTable;