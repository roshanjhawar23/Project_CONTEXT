import {
    Activity,
    AlertTriangle,
    BrainCircuit,
    CheckCircle2,
    ShieldCheck,
    Thermometer,
    Wrench
} from "lucide-react";

const events = [
    {
        time: "10:21",
        title: "Boiler Started",
        description:
            "Boiler-02 entered normal operating mode.",
        icon: <Activity className="text-blue-600" size={24} />,
        color: "border-blue-500",
        bg: "bg-blue-50"
    },
    {
        time: "10:26",
        title: "Worker Entered Hazard Zone",
        description:
            "Worker W104 detected inside Boiler Zone B.",
        icon: <ShieldCheck className="text-green-600" size={24} />,
        color: "border-green-500",
        bg: "bg-green-50"
    },
    {
        time: "10:28",
        title: "Permit Validation Failed",
        description:
            "Digital work permit expired before maintenance completion.",
        icon: <AlertTriangle className="text-yellow-600" size={24} />,
        color: "border-yellow-500",
        bg: "bg-yellow-50"
    },
    {
        time: "10:31",
        title: "Temperature Critical",
        description:
            "Sensor reported Boiler-02 temperature at 96°C.",
        icon: <Thermometer className="text-red-600" size={24} />,
        color: "border-red-500",
        bg: "bg-red-50"
    },
    {
        time: "10:32",
        title: "Operational Context Created",
        description:
            "Context Engine correlated sensor, permit, worker and maintenance data.",
        icon: <BrainCircuit className="text-purple-600" size={24} />,
        color: "border-purple-500",
        bg: "bg-purple-50"
    },
    {
        time: "10:33",
        title: "Maintenance Verification Failed",
        description:
            "Preventive maintenance overdue by 12 days.",
        icon: <Wrench className="text-orange-600" size={24} />,
        color: "border-orange-500",
        bg: "bg-orange-50"
    },
    {
        time: "10:34",
        title: "AI Decision Generated",
        description:
            "Decision Engine recommended immediate shutdown.",
        icon: <CheckCircle2 className="text-emerald-600" size={24} />,
        color: "border-emerald-500",
        bg: "bg-emerald-50"
    }
];

export default function InvestigationTimeline() {
    return (
        <div className="rounded-xl border bg-white p-6 shadow-lg">

            <div className="flex items-center justify-between mb-8">

                <div>

                    <h2 className="text-2xl font-bold">
                        Investigation Timeline
                    </h2>

                    <p className="text-gray-500 mt-1">
                        Chronological sequence reconstructed by the Operational Context Engine.
                    </p>

                </div>

                <span className="rounded-full bg-indigo-100 px-4 py-2 text-sm font-semibold text-indigo-700">
                    7 Events
                </span>

            </div>

            <div className="space-y-6">

                {events.map((event, index) => (

                    <div
                        key={index}
                        className={`border-l-4 ${event.color} pl-6 relative`}
                    >

                        <div
                            className={`absolute -left-[13px] top-3 h-5 w-5 rounded-full border-4 border-white ${event.bg}`}
                        />

                        <div className={`rounded-xl ${event.bg} p-5`}>

                            <div className="flex items-start gap-4">

                                <div className="mt-1">
                                    {event.icon}
                                </div>

                                <div className="flex-1">

                                    <div className="flex items-center justify-between">

                                        <h3 className="text-lg font-bold">
                                            {event.title}
                                        </h3>

                                        <span className="rounded-full bg-white px-3 py-1 text-sm font-semibold shadow">
                                            {event.time}
                                        </span>

                                    </div>

                                    <p className="mt-2 text-gray-600 leading-7">
                                        {event.description}
                                    </p>

                                </div>

                            </div>

                        </div>

                    </div>

                ))}

            </div>

        </div>
    );
}