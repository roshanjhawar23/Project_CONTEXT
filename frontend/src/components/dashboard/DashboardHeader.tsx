import {
    CalendarDays,
    RefreshCw,
    ShieldCheck,
    BrainCircuit
} from "lucide-react";

interface DashboardHeaderProps {
    title: string;
    subtitle: string;
    lastUpdated?: string;
    onRefresh?: () => void;
}

const DashboardHeader = ({
    title,
    subtitle,
    lastUpdated,
    onRefresh
}: DashboardHeaderProps) => {

    const currentDate = new Intl.DateTimeFormat("en-IN", {
        weekday: "long",
        day: "2-digit",
        month: "long",
        year: "numeric"
    }).format(new Date());

    return (
        <div className="flex flex-col gap-6 rounded-2xl border border-slate-200 bg-white p-7 shadow-lg hover:shadow-xl transition-all duration-300 lg:flex-row lg:items-center lg:justify-between">

            {/* Left */}

            <div>

                <h1 className="text-4xl font-extrabold tracking-tight text-slate-900">
                    {title}
                </h1>

                <p className="mt-3 text-lg text-gray-500">
                    {subtitle}
                </p>

                <div className="mt-4 flex items-center gap-2 text-sm text-text-secondary">

                    <CalendarDays size={16} />

                    <span>{currentDate}</span>

                </div>

            </div>

            {/* Right */}

            <div className="flex flex-col items-start gap-4 lg:items-end">

                <div className="flex flex-wrap gap-3">

    <div className="flex items-center gap-2 rounded-full bg-green-100 px-4 py-2">

        <ShieldCheck
            size={18}
            className="text-green-700"
        />

        <span className="font-semibold text-green-700">
            Plant Operational
        </span>

    </div>


    <div className="flex items-center gap-2 rounded-full bg-purple-100 px-4 py-2">

        <BrainCircuit
            size={18}
            className="text-purple-700"
        />

        <span className="font-semibold text-purple-700">
            AI Engine Active
        </span>

    </div>

</div>

                <div className="rounded-xl bg-slate-50 px-5 py-3">

    <p className="text-xs uppercase tracking-wide text-gray-500">
        Last Synchronization
    </p>

    <div className="mt-1 font-bold text-slate-900">

        {lastUpdated ?? "Just now"}

    </div>

</div>
                <button
                    onClick={onRefresh}
                    className="flex items-center gap-2 rounded-xl bg-blue-600 px-5 py-3 font-semibold text-white shadow transition hover:bg-blue-700"
                >

                    <RefreshCw size={18} />

                    Refresh Data

                </button>

            </div>

        </div>
    );
};

export default DashboardHeader;