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

const Dashboard = () => {

    const { data, isLoading, error } = useDashboard();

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

    return (

        <div className="space-y-6">

            <DashboardHeader
                title="Operational Overview"
                subtitle="Real-time situational awareness across the industrial plant."
                lastUpdated="22 Jul 2026 • 11:45 AM"
            />
            <div className="grid gap-4 md:grid-cols-4">

    <div className="rounded-xl bg-green-50 border border-green-200 p-4 shadow">
        <div className="flex items-center gap-3">
            <ShieldCheck className="text-green-600" size={24} />
            <div>
                <p className="text-sm text-gray-500">Plant Status</p>
                <h3 className="font-bold text-green-700">
                    Operational
                </h3>
            </div>
        </div>
    </div>

    <div className="rounded-xl bg-blue-50 border border-blue-200 p-4 shadow">
        <div className="flex items-center gap-3">
            <Activity className="text-blue-600" size={24} />
            <div>
                <p className="text-sm text-gray-500">
                    System Load
                </p>
                <h3 className="font-bold text-blue-700">
                    84%
                </h3>
            </div>
        </div>
    </div>

    <div className="rounded-xl bg-purple-50 border border-purple-200 p-4 shadow">
        <div className="flex items-center gap-3">
            <Clock3 className="text-purple-600" size={24} />
            <div>
                <p className="text-sm text-gray-500">
                    Current Shift
                </p>
                <h3 className="font-bold text-purple-700">
                    Shift B
                </h3>
            </div>
        </div>
    </div>

    <div className="rounded-xl bg-red-50 border border-red-200 p-4 shadow">
        <div className="flex items-center gap-3">
            <BrainCircuit className="text-red-600" size={24} />
            <div>
                <p className="text-sm text-gray-500">
                    AI Alert Level
                </p>
                <h3 className="font-bold text-red-700">
                    Critical
                </h3>
            </div>
        </div>
    </div>

</div>
<div className="flex items-center justify-between">

    <div>

        <h2 className="text-2xl font-bold">
            Executive Dashboard
        </h2>

        <p className="text-gray-500">
            Live operational KPIs powered by the Context Engine
        </p>

    </div>

</div>

            {/* KPI Cards */}

            <div className="grid gap-6 md:grid-cols-2 xl:grid-cols-4 items-stretch">

                <KPICard
                    title="Operational Machines"
                    value={data.machines}
                    icon={Factory}
                    iconColor="text-blue-600"
                    trend={5.4}
                    trendLabel="vs yesterday"
                />

                <KPICard
                    title="Workers On Shift"
                    value={data.workers}
                    icon={Users}
                    iconColor="text-green-600"
                    trend={2.1}
                    trendLabel="current shift"
                />

                <KPICard
                    title="Active Incidents"
                    value={data.incidents}
                    icon={AlertTriangle}
                    iconColor="text-red-600"
                    trend={-12}
                    trendLabel="last 24 hrs"
                />

                <KPICard
                    title="AI Confidence"
                    value="96%"
                    icon={BrainCircuit}
                    iconColor="text-violet-600"
                    trend={4.8}
                    trendLabel="reasoning accuracy"
                />

            </div>
<div className="rounded-xl border bg-gradient-to-r from-slate-900 to-slate-800 p-6 text-white shadow-xl">

    <h2 className="text-2xl font-bold">
        AI Executive Summary
    </h2>

    <p className="mt-4 text-slate-300 leading-7">

        The Operational Context Engine has fused telemetry,
        permits, worker activity and maintenance history.
        Current plant operations remain stable; however,
        Boiler-02 exhibits elevated thermal behaviour,
        requiring continuous monitoring.

    </p>

</div>
            {/* Health + AI */}

            <div className="grid gap-6 xl:grid-cols-2">

                <SystemHealthCard
                    title="Plant Health"
                    systems={data.system_health}
                />

                <AIInsightsCard
                    confidence={96}
                    generatedAt="22 Jul 2026 • 11:42 AM"
                    insights={data.insights}
                />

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