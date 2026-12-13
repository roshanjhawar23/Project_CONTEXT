import { useMemo, useRef, useState } from "react";
import ReactFlow, { Background, Controls, MarkerType, MiniMap, ReactFlowInstance } from "reactflow";
import type { Edge, Node } from "reactflow";

import "reactflow/dist/style.css";

import GraphDetails from "../components/graph/GraphDetails";
import QueryState from "@/components/common/QueryState";
import { useGraph } from "@/hooks/useOperations";
import type { GraphNode } from "@/types/operations";

const COLUMN: Record<GraphNode["type"], number> = {
    incident: 0,
    permit: 1,
    worker: 2,
    zone: 3,
    machine: 4,
    sensor: 5
};

const COLOR: Record<GraphNode["type"], string> = {
    incident: "#dc2626",
    permit: "#ea580c",
    worker: "#2563eb",
    zone: "#7c3aed",
    machine: "#0f766e",
    sensor: "#475569"
};

export default function KnowledgeGraph() {
    const { data, isLoading, error } = useGraph();
    const [selectedId, setSelectedId] = useState<string | null>(null);
    const [search, setSearch] = useState("");
    const [flow, setFlow] = useState<ReactFlowInstance | null>(null);
    const wrapper = useRef<HTMLDivElement>(null);

    const { nodes, edges } = useMemo(() => {
        if (!data) return { nodes: [] as Node[], edges: [] as Edge[] };

        const rows: Record<number, number> = {};
        const nodes: Node[] = data.nodes.map((n) => {
            const col = COLUMN[n.type];
            const row = (rows[col] = (rows[col] ?? -1) + 1);
            const selected = n.id === selectedId;
            return {
                id: n.id,
                position: { x: col * 230, y: row * 70 },
                data: { label: n.label },
                style: {
                    background: COLOR[n.type],
                    color: "#fff",
                    borderRadius: 10,
                    padding: 8,
                    width: 170,
                    fontSize: 12,
                    fontWeight: 600,
                    textAlign: "center" as const,
                    border: n.alert ? "3px solid #fbbf24" : selected ? "3px solid #111827" : "none",
                    boxShadow: selected ? "0 0 0 4px rgba(37,99,235,.35)" : undefined
                }
            };
        });

        const edges: Edge[] = data.edges.map((e) => ({
            id: e.id,
            source: e.source,
            target: e.target,
            label: e.label,
            labelStyle: { fontSize: 10 },
            markerEnd: { type: MarkerType.ArrowClosed }
        }));

        return { nodes, edges };
    }, [data, selectedId]);

    const selectedNode = data?.nodes.find((n) => n.id === selectedId) ?? null;
    const labelFor = (id: string) => data?.nodes.find((n) => n.id === id)?.label ?? id;

    const handleSearch = () => {
        const term = search.trim().toLowerCase();
        const match = data?.nodes.find((n) => n.label.toLowerCase().includes(term));
        if (match) {
            setSelectedId(match.id);
            flow?.fitView({ nodes: [{ id: match.id }], duration: 600, maxZoom: 1.2 });
        }
    };

    const toggleFullscreen = () => {
        if (document.fullscreenElement) document.exitFullscreen();
        else wrapper.current?.requestFullscreen();
    };

    return (
        <div className="space-y-6">
            <div className="rounded-xl border border-border bg-surface p-6 shadow-card">
                <div className="flex flex-wrap items-center justify-between gap-4">
                    <div>
                        <h1 className="text-3xl font-bold text-text-primary">Knowledge Graph</h1>
                        <p className="mt-2 text-text-secondary">
                            Incidents, permits, people, zones, machines and sensors, linked as stored. Amber borders mark items needing attention.
                        </p>
                    </div>
                    <div className="flex gap-2">
                        <input
                            value={search}
                            onChange={(e) => setSearch(e.target.value)}
                            onKeyDown={(e) => e.key === "Enter" && handleSearch()}
                            placeholder="Search e.g. BLR-01, HW-2041"
                            className="w-64 rounded-lg border px-3 py-2"
                        />
                        <button onClick={handleSearch} className="rounded-lg bg-primary px-4 text-white">
                            Search
                        </button>
                        <button onClick={() => flow?.fitView({ padding: 0.2, duration: 600 })} className="rounded-lg border px-3">
                            Reset
                        </button>
                        <button onClick={toggleFullscreen} className="rounded-lg border px-3">
                            Fullscreen
                        </button>
                    </div>
                </div>
                <div className="mt-4 flex flex-wrap gap-4 text-sm">
                    {(Object.keys(COLOR) as GraphNode["type"][]).map((type) => (
                        <span key={type} className="flex items-center gap-2 capitalize">
                            <span className="h-3 w-3 rounded-full" style={{ background: COLOR[type] }} />
                            {type}
                        </span>
                    ))}
                </div>
            </div>

            <QueryState isLoading={isLoading} error={error}>
                <div className="grid gap-6 xl:grid-cols-[1fr_340px]">
                    <div ref={wrapper} className="h-[680px] rounded-xl border border-border bg-white shadow-card">
                        <ReactFlow
                            nodes={nodes}
                            edges={edges}
                            onInit={setFlow}
                            onNodeClick={(_, node) => setSelectedId(node.id)}
                            fitView
                            minZoom={0.2}
                        >
                            <Background />
                            <Controls />
                            <MiniMap />
                        </ReactFlow>
                    </div>
                    <GraphDetails node={selectedNode} edges={data?.edges ?? []} labelFor={labelFor} />
                </div>
            </QueryState>
        </div>
    );
}
