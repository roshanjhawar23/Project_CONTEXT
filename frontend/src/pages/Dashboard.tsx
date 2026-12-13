import {
    AlertTriangle,
    BrainCircuit,
    Factory,
    Users,
    Activity,
    ShieldCheck,
    Clock3,
} from "lucide-react";

import DashboardHeader from "@/components/dashboard/DashboardHeader";
import KPICard from "@/components/dashboard/KPICard";
import SystemHealthCard from "@/components/dashboard/SystemHealthCard";
import AIInsightsCard from "@/components/dashboard/AIInsightsCard";
import RecentIncidentsTable from "@/components/dashboard/RecentIncidentsTable";
import SystemMetricsChart from "@/components/dashboard/SystemMetricsChart";

import { useDashboard } from "@/hooks/useDashboard";

const tones = {
    red: "border-red-200 bg-red-50 text-red-700",
    orange: "border-orange-200 bg-orange-50 text-orange-700",
    yellow: "border-yellow-200 bg-yellow-50 text-yellow-700",
    green: "border-green-200 bg-green-50 text-green-700",
    blue: "border-blue-200 bg-blue-50 text-blue-700"
};

const StatusCard = ({ icon, label, value, tone }: { icon: React.ReactNode; label: string; value: string; tone: keyof typeof tones }) => (
    <div className={`rounded-xl border p-4 shadow ${tones[tone]}`}>
        <div className="flex items-center gap-3">
            {icon}
            <div>
                <p className="text-sm text-gray-500">{label}</p>
                <h3 className="font-bold">{value}</h3>
            </div>
        </div>
    </div>
);

const Dashboard = () => {

    const { data, isLoading, error, dataUpdatedAt, refetch } = useDashboard();

    if (isLoading) {
        return (
            <div className="flex h-[80vh] items-center justify-center text-lg font-semibold">
                Loading Dashboard...
            </div>
        );
    }

    if (error || !data) {
        return (
            <div className="flex h-[80vh] items-center justify-center text-red-600 text-lg font-semibold">
                Failed to load dashboard.
            </div>
        );
    }

    const rank = { Healthy: 0, Monitoring: 1, Warning: 2, Critical: 3 } as const;
    const worst = data.system_health.reduce<keyof typeof rank>(
        (top, zone) => (rank[zone.status] > rank[top] ? zone.status : top),
        "Healthy"
    );
    const atRisk = data.system_health.filter((zone) => zone.status === "Critical" || zone.status === "Warning").length;
    const criticalZones = data.system_health.filter((zone) => zone.status === "Critical").map((zone) => zone.system);
    const top = data.insights[0];
    const summary = top
        ? `${criticalZones.length > 0 ? `Critical: ${criticalZones.join(", ")}. ` : ""}Top finding: ${top.title}. ${top.description}`
        : "All zones are within their limits. No permit, equipment or maintenance issues were found.";

    return (

        <div className="space-y-6">

            <DashboardHeader
                title="Operational Overview"
                subtitle="Permits, equipment readings and maintenance, correlated across the plant."
                lastUpdated={new Date(dataUpdatedAt).toLocaleString()}
                onRefresh={() => refetch()}
            />

            <div className="grid gap-4 md:grid-cols-4">
                <StatusCard
                    icon={<ShieldCheck size={24} />}
                    label="Plant status"
                    value={worst === "Critical" ? "Attention needed" : worst === "Warning" ? "Warnings" : worst === "Monitoring" ? "Monitoring" : "Operational"}
                    tone={worst === "Critical" ? "red" : worst === "Warning" ? "orange" : worst === "Monitoring" ? "yellow" : "green"}
                />
                <StatusCard
                    icon={<Activity size={24} />}
                    label="Zones needing attention"
                    value={`${atRisk} of ${data.system_health.length}`}
                    tone={atRisk > 0 ? "orange" : "green"}
                />
                <StatusCard
                    icon={<Clock3 size={24} />}
                    label="Permits on record"
                    value={String(data.permits)}
                    tone="blue"
                />
                <StatusCard
                    icon={<AlertTriangle size={24} />}
                    label="Highest alert level"
                    value={worst}
                    tone={worst === "Critical" ? "red" : worst === "Warning" ? "orange" : worst === "Monitoring" ? "yellow" : "green"}
                />
            </div>

            <div className="grid items-stretch gap-6 md:grid-cols-2 xl:grid-cols-4">
                <KPICard title="Machines" value={data.machines} icon={Factory} iconColor="text-blue-600" />
                <KPICard title="Workers" value={data.workers} icon={Users} iconColor="text-green-600" />
                <KPICard title="Incidents" value={data.incidents} icon={AlertTriangle} iconColor="text-red-600" />
                <KPICard title="Active alerts" value={data.alerts} icon={BrainCircuit} iconColor="text-violet-600" />
            </div>

            <div className="rounded-xl border bg-gradient-to-r from-slate-900 to-slate-800 p-6 text-white shadow-xl">
                <h2 className="text-2xl font-bold">Summary</h2>
                <p className="mt-4 leading-7 text-slate-300">{summary}</p>
            </div>

            {/* Health + AI */}

            <div className="grid gap-6 xl:grid-cols-2">

                <SystemHealthCard
                    title="Plant Health"
                    systems={data.system_health}
                />

                <AIInsightsCard insights={data.insights} />

            </div>

            {/* Charts */}
<div className="rounded-xl border bg-white p-5 shadow-lg">
            <SystemMetricsChart
                title="Operational Metrics"
                data={data.metrics}
            />
</div>
            {/* Recent Incidents */}
<h2 className="text-2xl font-bold">
    Incident Timeline
</h2>
            <RecentIncidentsTable
                incidents={data.recent_incidents}
            />

        </div>

    );

};

export default Dashboard;