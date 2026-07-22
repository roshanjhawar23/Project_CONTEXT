import type { ReactNode } from "react";
import {
    AlertTriangle,
    BrainCircuit,
    CheckCircle2,
    Cpu,
    ShieldAlert,
    Thermometer
} from "lucide-react";

type Props = {
    node: string | null;
};

const details: Record<
    string,
    {
        title: string;
        type: string;
        status: string;
        description: string;
        risk: string;
        recommendation: string;
        confidence: string;
        icon: ReactNode;
    }
> = {
    worker: {
        title: "Worker W104",
        type: "Personnel",
        status: "Inside Zone B",
        description:
            "Worker entered the hazardous boiler area while an invalid work permit was active.",
        risk: "HIGH",
        recommendation:
            "Evacuate worker and verify authorization before restarting operations.",
        confidence: "94%",
        icon: <ShieldAlert className="text-orange-600" size={34} />
    },

    permit: {
        title: "Permit PT-204",
        type: "Safety Permit",
        status: "Expired",
        description:
            "The work permit expired before maintenance activities were completed.",
        risk: "CRITICAL",
        recommendation:
            "Issue a new permit and revalidate all safety conditions.",
        confidence: "98%",
        icon: <CheckCircle2 className="text-red-600" size={34} />
    },

    machine: {
        title: "Boiler-02",
        type: "Industrial Boiler",
        status: "Critical Temperature",
        description:
            "Temperature exceeded operational threshold and reached 96°C.",
        risk: "CRITICAL",
        recommendation:
            "Shutdown Boiler-02 immediately and inspect cooling systems.",
        confidence: "96%",
        icon: <Thermometer className="text-red-600" size={34} />
    },

    sensor: {
        title: "Temperature Sensor",
        type: "IoT Sensor",
        status: "Alert",
        description:
            "Continuous abnormal readings detected for the last 6 minutes.",
        risk: "HIGH",
        recommendation:
            "Validate sensor readings and compare with redundant sensors.",
        confidence: "95%",
        icon: <Cpu className="text-red-600" size={34} />
    },

    maintenance: {
        title: "Maintenance Record",
        type: "Maintenance",
        status: "Overdue",
        description:
            "Scheduled preventive maintenance is overdue by 12 days.",
        risk: "HIGH",
        recommendation:
            "Perform emergency maintenance before resuming operations.",
        confidence: "93%",
        icon: <AlertTriangle className="text-yellow-600" size={34} />
    },

    incident: {
        title: "Incident INC-1024",
        type: "Thermal Anomaly",
        status: "Active",
        description:
            "Operational Context Engine linked worker activity, permit status and sensor readings into a single incident.",
        risk: "CRITICAL",
        recommendation:
            "Activate emergency response procedure.",
        confidence: "97%",
        icon: <AlertTriangle className="text-red-600" size={34} />
    },

    decision: {
        title: "AI Decision",
        type: "Decision Engine",
        status: "Completed",
        description:
            "The AI recommends immediate shutdown based on contextual evidence collected from multiple systems.",
        risk: "96% Confidence",
        recommendation:
            "Shutdown Boiler-02 • Notify Supervisor • Dispatch Safety Team",
        confidence: "96%",
        icon: <BrainCircuit className="text-purple-600" size={34} />
    }
};

export default function GraphDetails({ node }: Props) {

    if (!node) {
        return (
            <div className="rounded-xl border bg-white shadow-lg p-6 h-full">

                <h2 className="text-2xl font-bold">
                    AI Investigation Panel
                </h2>

                <p className="mt-5 text-gray-500">
                    Select a node from the Knowledge Graph to inspect its
                    operational context, associated risks and AI
                    recommendations.
                </p>

            </div>
        );
    }

    const item = details[node as keyof typeof details];
if (!item) {
    return null;
}
    return (

        <div className="rounded-xl border bg-white shadow-lg p-6 h-full">

            <div className="flex items-center gap-4">

                {item.icon}

                <div>

                    <h2 className="text-2xl font-bold">
                        {item.title}
                    </h2>

                    <p className="text-gray-500">
                        {item.type}
                    </p>

                </div>

            </div>

            <div className="mt-6 space-y-5">

                <div className="rounded-lg bg-blue-50 p-4">

                    <p className="text-sm text-gray-500">
                        Status
                    </p>

                    <h3 className="text-lg font-bold">
                        {item.status}
                    </h3>

                </div>

                <div className="rounded-lg bg-gray-50 p-4">

                    <p className="text-sm text-gray-500">
                        Description
                    </p>

                    <p className="mt-2">
                        {item.description}
                    </p>

                </div>

                <div className="rounded-lg bg-red-50 p-4">

                    <p className="text-sm text-gray-500">
                        Risk Level
                    </p>

                    <h3 className="text-xl font-bold text-red-600">
                        {item.risk}
                    </h3>

                </div>

                <div className="rounded-lg bg-green-50 p-4">

                    <p className="text-sm text-gray-500">
                        AI Recommendation
                    </p>

                    <p className="mt-2">
                        {item.recommendation}
                    </p>

                </div>

                <div className="rounded-lg bg-purple-50 p-4">

                    <p className="text-sm text-gray-500">
                        AI Confidence
                    </p>

                    <h3 className="text-3xl font-bold text-purple-700">
                        {item.confidence}
                    </h3>

                </div>

            </div>

        </div>

    );

}