import type { GraphEdge, GraphNode } from "@/types/operations";

interface Props {
    node: GraphNode | null;
    edges: GraphEdge[];
    labelFor: (id: string) => string;
}

const GraphDetails = ({ node, edges, labelFor }: Props) => {
    if (!node) {
        return (
            <div className="rounded-xl border border-border bg-surface p-6 text-text-secondary shadow-card">
                Click a node to see its details and connections.
            </div>
        );
    }

    const links = edges.filter((e) => e.source === node.id || e.target === node.id);

    return (
        <div className="space-y-4 rounded-xl border border-border bg-surface p-6 shadow-card">
            <div>
                <p className="text-xs font-bold uppercase tracking-wide text-text-secondary">{node.type}</p>
                <h3 className="text-xl font-semibold">{node.label}</h3>
                {node.alert && <p className="mt-1 text-sm font-semibold text-red-600">Needs attention</p>}
            </div>

            <dl className="space-y-1 text-sm">
                {Object.entries(node.properties).map(([key, value]) => (
                    <div key={key} className="flex justify-between gap-4">
                        <dt className="text-text-secondary">{key}</dt>
                        <dd className="text-right font-medium">{value}</dd>
                    </div>
                ))}
            </dl>

            <div>
                <p className="mb-1 text-sm font-semibold">Connections ({links.length})</p>
                <ul className="space-y-1 text-sm text-text-secondary">
                    {links.map((e) => (
                        <li key={e.id}>
                            {e.source === node.id
                                ? `${e.label} → ${labelFor(e.target)}`
                                : `${labelFor(e.source)} ${e.label} →`}
                        </li>
                    ))}
                </ul>
            </div>
        </div>
    );
};

export default GraphDetails;
