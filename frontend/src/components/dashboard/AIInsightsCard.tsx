import { Lightbulb } from "lucide-react";

interface Insight {
    id: number;
    title: string;
    description: string;
    severity: "Low" | "Medium" | "High";
}

interface InsightsCardProps {
    insights: Insight[];
}

const severityStyles = {
    Low: "bg-green-100 text-green-700",
    Medium: "bg-yellow-100 text-yellow-700",
    High: "bg-red-100 text-red-700"
};

/** The most severe findings produced by the rule engine across all zones. */
const AIInsightsCard = ({ insights }: InsightsCardProps) => (
    <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-lg">
        <div className="mb-6 flex items-center gap-3">
            <div className="rounded-xl bg-violet-100 p-3 text-violet-700">
                <Lightbulb size={24} />
            </div>
            <div>
                <h2 className="text-xl font-bold">Key Findings</h2>
                <p className="text-sm text-text-secondary">Most severe issues found by the rules across all zones.</p>
            </div>
        </div>

        {insights.length === 0 && <p className="text-text-secondary">No findings: everything is within limits.</p>}

        <div className="space-y-4">
            {insights.map((insight) => (
                <div key={insight.id} className="rounded-xl border border-slate-200 p-4">
                    <div className="mb-1 flex items-center justify-between gap-3">
                        <h3 className="font-semibold">{insight.title}</h3>
                        <span className={`shrink-0 rounded-full px-3 py-1 text-xs font-bold ${severityStyles[insight.severity]}`}>
                            {insight.severity}
                        </span>
                    </div>
                    <p className="text-sm text-gray-600">{insight.description}</p>
                </div>
            ))}
        </div>
    </div>
);

export default AIInsightsCard;
