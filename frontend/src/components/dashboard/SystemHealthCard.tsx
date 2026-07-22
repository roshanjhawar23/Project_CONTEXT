interface SystemStatus {
    system: string;
    status: "Healthy" | "Monitoring" | "Warning" | "Critical";
}

interface SystemHealthCardProps {
    title: string;
    systems: SystemStatus[];
}

const statusStyles = {
    Healthy: {
        badge: "bg-green-100 text-green-700",
        dot: "bg-green-500"
    },
    Monitoring: {
        badge: "bg-yellow-100 text-yellow-700",
        dot: "bg-yellow-500"
    },
    Warning: {
        badge: "bg-orange-100 text-orange-700",
        dot: "bg-orange-500"
    },
    Critical: {
        badge: "bg-red-100 text-red-700",
        dot: "bg-red-500"
    }
};

const SystemHealthCard = ({
    title,
    systems
}: SystemHealthCardProps) => {
    return (
        <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-lg hover:shadow-2xl transition-all duration-300">

            <div className="mb-6">

                <h2 className="text-2xl font-bold text-slate-900">
                    {title}
                </h2>

                <p className="mt-2 text-sm text-gray-500">
                    Live operational status of industrial assets.
                </p>

            </div>
<div className="mb-6 rounded-xl border border-green-200 bg-green-50 p-4">

    <div className="flex items-center justify-between">

        <div>

            <p className="text-sm text-gray-500">
                Overall Plant Health
            </p>

            <h3 className="mt-1 text-3xl font-extrabold text-green-700">
                96%
            </h3>

        </div>

        <span className="rounded-full bg-green-600 px-4 py-2 text-sm font-semibold text-white">
            HEALTHY
        </span>

    </div>

</div>
            <div className="space-y-4">

                {systems.map((system) => {

                    const style = statusStyles[system.status];

                    return (

                        <div
                            key={system.system}
                            className="flex items-center justify-between rounded-xl border border-slate-200 bg-slate-50 px-5 py-4 transition hover:bg-white hover:shadow"
                        >

                            <div className="flex items-center gap-3">

                                <div
                                    className={`h-4 w-4 rounded-full shadow ${style.dot}`}
                                />

                                <span className="font-semibold text-slate-900">
                                    {system.system}
                                </span>

                            </div>

                            <span
                                className={`rounded-full px-4 py-1.5 text-xs font-bold shadow ${style.badge}`}
                            >
                                {system.status}
                            </span>

                        </div>

                    );

                })}

            </div>
 <div className="mt-6 border-t pt-4">

                <div className="flex items-center justify-between">

                    <span className="text-sm text-gray-500">
                        Systems Monitored
                    </span>

                    <span className="font-bold text-slate-900">
                        {systems.length}
                    </span>

                </div>

            </div>
        </div>
    );
};

export default SystemHealthCard;