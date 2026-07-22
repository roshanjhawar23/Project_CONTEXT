import {
    ArrowDownRight,
    ArrowUpRight,
    Sparkles,
} from "lucide-react";

interface KPICardProps {
    title: string;
    value: string | number;
    icon: React.ElementType;
    iconColor?: string;
    trend?: number;
    trendLabel?: string;
}

const KPICard = ({
    title,
    value,
    icon: Icon,
    iconColor = "text-primary",
    trend,
    trendLabel
}: KPICardProps) => {

    const positive = trend !== undefined && trend >= 0;

    return (
        <div className="group rounded-2xl border border-slate-200 bg-white p-6 shadow-md transition-all duration-300 hover:-translate-y-2 hover:shadow-2xl">

            <div className="flex items-center justify-between">

                <div>

                    <p className="text-sm font-semibold uppercase tracking-wide text-gray-500">
                        {title}
                    </p>

                    <h2 className="mt-3 text-4xl font-extrabold text-slate-900">
                        {value}
                    </h2>

                </div>

        <div
    className={`flex h-16 w-16 items-center justify-center rounded-2xl bg-gradient-to-br from-slate-100 to-slate-200 ${iconColor} transition-transform duration-300 group-hover:scale-110`}
>
                    <Icon size={30} strokeWidth={2.3} />
                </div>

            </div>

        {trend !== undefined && (

            <div className="mt-6 flex items-center justify-between">

                <div className="flex items-center gap-2">

                    {positive ? (
                        <ArrowUpRight
                            size={18}
                            className="text-green-600"
                        />
                    ) : (
                        <ArrowDownRight
                            size={18}
                            className="text-red-600"
                        />
                    )}

                    <span
                        className={`font-bold ${
                            positive
                                ? "text-green-600"
                                : "text-red-600"
                        }`}
                    >
                        {Math.abs(trend)}%
                    </span>

                    <span className="text-sm text-gray-500">
                        {trendLabel}
                    </span>

                </div>

                <div className="rounded-full bg-blue-100 p-2">
                    <Sparkles
                        size={16}
                        className="text-blue-600"
                    />
                </div>

            </div>

        )}

        <div className="mt-5 flex items-center justify-between border-t pt-4">

            <span className="text-xs uppercase tracking-wide text-gray-400">
                Live Monitoring
            </span>

            <span className="rounded-full bg-green-100 px-3 py-1 text-xs font-semibold text-green-700">
                Active
            </span>

        </div>

    </div>

);

};

export default KPICard;