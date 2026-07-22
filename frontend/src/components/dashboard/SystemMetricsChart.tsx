import {
    Bar,
    BarChart,
    CartesianGrid,
    Legend,
    ResponsiveContainer,
    Tooltip,
    XAxis,
    YAxis
} from "recharts";

interface MetricData {
    name: string;
    utilization: number;
    safety: number;
}

interface SystemMetricsChartProps {
    title: string;
    data: MetricData[];
}

const SystemMetricsChart = ({
    title,
    data
}: SystemMetricsChartProps) => {
    return (
        <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-lg hover:shadow-2xl transition-all duration-300">

            <div className="mb-6">

                <h2 className="text-2xl font-bold text-slate-900">
                    {title}
                </h2>

                <p className="mt-2 text-sm text-gray-500">
                    Machine utilization and safety score by production area.
                </p>

            </div>
<div className="mb-6 flex flex-wrap gap-3">

    <span className="rounded-full bg-blue-100 px-4 py-2 text-sm font-semibold text-blue-700">
        Live Analytics
    </span>

    <span className="rounded-full bg-green-100 px-4 py-2 text-sm font-semibold text-green-700">
        Updated Every Minute
    </span>

    <span className="rounded-full bg-violet-100 px-4 py-2 text-sm font-semibold text-violet-700">
        AI Verified
    </span>

</div>
            <div className="h-96">

                <ResponsiveContainer width="100%" height="100%">

                    <BarChart data={data}>

                        <CartesianGrid
    strokeDasharray="4 4"
    stroke="#e5e7eb"
/>

                        <XAxis
    dataKey="name"
    tick={{ fontSize: 12 }}
/>
<YAxis
    tick={{ fontSize: 12 }}
/>

                       <Tooltip
    contentStyle={{
        borderRadius: 12,
        border: "1px solid #e5e7eb",
    }}
/>
<Legend
    wrapperStyle={{
        paddingTop: 20,
    }}
/>

                        <Bar
                            dataKey="utilization"
                            name="Utilization (%)"
                            fill="#2563EB"
                            radius={[8, 8, 0, 0]}
                        />

                        <Bar
                            dataKey="safety"
                            name="Safety Score"
                            fill="#16A34A"
                            radius={[8, 8, 0, 0]}
                        />

                    </BarChart>

                </ResponsiveContainer>

            </div>
<div className="mt-6 border-t pt-4 flex items-center justify-between">

    <span className="text-sm text-gray-500">
        Metrics Monitored
    </span>

    <span className="font-bold text-slate-900">
        {data.length}
    </span>

</div>
        </div>
    );
};

export default SystemMetricsChart;