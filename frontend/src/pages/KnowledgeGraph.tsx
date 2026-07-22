import { useState, useRef } from "react";
import ReactFlow, {
    ReactFlowInstance,
    Background,
    Controls,
    MiniMap,
    MarkerType,
    Node,
    Edge
} from "reactflow";

import "reactflow/dist/style.css";
import GraphDetails from "../components/graph/GraphDetails";

const nodes: Node[] = [

    {
        id: "worker",
        position: { x: 100, y: 250 },
        data: { label: "👷 Worker W104" },
        style: {
             stroke: "#2563eb",
             strokeWidth: 2,
            background: "#2563eb",
            color: "#ffffff",
            borderRadius: 10,
            padding: 10,
            width: 150,
            textAlign: "center",
            fontWeight: 600,
            border: "2px solid #1d4ed8"
        }
    },

    {
        id: "permit",
        position: { x: 380, y: 250 },
        data: { label: "📄 Permit PT-204" },
        style: {
            stroke: "#f59e0b",
            strokeWidth: 2,
            background: "#f59e0b",
            color: "#ffffff",
            borderRadius: 10,
            padding: 10,
            width: 150,
            textAlign: "center",
            fontWeight: 600,
            border: "2px solid #d97706"
        }
    },

    {
        id: "machine",
        position: { x: 700, y: 250 },
        data: { label: "⚙ Boiler-02" },
        style: {
            stroke: "#16a34a",
    strokeWidth: 2,
            background: "#16a34a",
            color: "#ffffff",
            borderRadius: 10,
            padding: 10,
            width: 150,
            textAlign: "center",
            fontWeight: 600,
            border: "2px solid #15803d"
        }
    },

    {
        id: "sensor",
        position: { x: 700, y: 60 },
        data: { label: "🌡 Temperature Sensor" },
        style: {
            stroke: "#dc2626",
    strokeWidth: 2,
            background: "#dc2626",
            color: "#ffffff",
            borderRadius: 10,
            padding: 10,
            width: 170,
            textAlign: "center",
            fontWeight: 600,
            border: "2px solid #991b1b"
        }
    },

    {
        id: "maintenance",
        position: { x: 1020, y: 250 },
        data: { label: "🛠 Maintenance" },
        style: {
             stroke: "#7c3aed",
    strokeWidth: 2,
            background: "#7c3aed",
            color: "#ffffff",
            borderRadius: 10,
            padding: 10,
            width: 170,
            textAlign: "center",
            fontWeight: 600,
            border: "2px solid #5b21b6"
        }
    },

    {
        id: "incident",
        position: { x: 1360, y: 250 },
        data: { label: "🚨 Incident INC-1024" },
        style: {
            stroke: "#0891b2",
    strokeWidth: 2,
            background: "#ef4444",
            color: "#ffffff",
            borderRadius: 10,
            padding: 10,
            width: 180,
            textAlign: "center",
            fontWeight: 600,
            border: "2px solid #b91c1c"
        }
    },

    {
        id: "decision",
        position: { x: 1710, y: 250 },
        data: { label: "🤖 AI Decision" },
        style: {
            background: "#0891b2",
            color: "#ffffff",
            borderRadius: 10,
            padding: 10,
            width: 170,
            textAlign: "center",
            fontWeight: 600,
            border: "2px solid #0e7490"
        }
    }

];
const edges: Edge[] = [

    {
        id: "e1",
        source: "worker",
        target: "permit",
        animated: true,
        label: "Uses",
        markerEnd: {
            type: MarkerType.ArrowClosed
        }
    },

    {
        id: "e2",
        source: "permit",
        target: "machine",
        animated: true,
        label: "Authorizes",
        markerEnd: {
            type: MarkerType.ArrowClosed
        }
    },

    {
        id: "e3",
        source: "sensor",
        target: "machine",
        animated: true,
        label: "Monitors",
        markerEnd: {
            type: MarkerType.ArrowClosed
        }
    },

    {
        id: "e4",
        source: "machine",
        target: "maintenance",
        animated: true,
        label: "Requires",
        markerEnd: {
            type: MarkerType.ArrowClosed
        }
    },

    {
        id: "e5",
        source: "maintenance",
        target: "incident",
        animated: true,
        label: "Contributed",
        markerEnd: {
            type: MarkerType.ArrowClosed
        }
    },

    {
        id: "e6",
        source: "incident",
        target: "decision",
        animated: true,
        label: "Triggers",
        markerEnd: {
            type: MarkerType.ArrowClosed
        }
    },

    {
        id: "e7",
        source: "worker",
        target: "incident",
        animated: true,
        style: {
            stroke: "#ef4444",
            strokeWidth: 2
        },
        label: "Involved",
        markerEnd: {
            type: MarkerType.ArrowClosed
        }
    },

    {
        id: "e8",
        source: "sensor",
        target: "incident",
        animated: true,
        style: {
            stroke: "#dc2626",
            strokeWidth: 2
        },
        label: "Detected",
        markerEnd: {
            type: MarkerType.ArrowClosed
        }
    }

];
export default function KnowledgeGraph() {

    const [selectedNode, setSelectedNode] = useState<string | null>(null);
const [search, setSearch] = useState("");
const reactFlowWrapper = useRef<HTMLDivElement>(null);
const [flowInstance, setFlowInstance] = useState<ReactFlowInstance | null>(null);
const handleSearch = () => {
    const node = nodes.find((n) =>
        String(n.data.label)
            .toLowerCase()
            .includes(search.toLowerCase())
    );

    if (node) {
        setSelectedNode(node.id);
    }
};
const handleFullscreen = () => {
    if (!reactFlowWrapper.current) return;

    if (document.fullscreenElement) {
        document.exitFullscreen();
    } else {
        reactFlowWrapper.current.requestFullscreen();
    }
};
const handleResetView = () => {
    flowInstance?.fitView({
        padding: 0.25,
        duration: 800,
    });
};

const exportGraph = () => {
    window.print();
};
    return (

        <div className="space-y-6">

            {/* Header */}

            <div className="rounded-xl border bg-white p-6 shadow-lg">

    <div className="flex justify-between items-center">

        <div>

            <h1 className="text-4xl font-extrabold tracking-tight">
                Industrial Knowledge Graph
            </h1>

            <p className="mt-3 text-gray-600 text-lg">
                Interactive relationship graph connecting workers,
                permits, machines, IoT sensors, maintenance,
                incidents and AI decisions.
            </p>

        </div>

        <div className="flex gap-2">

            <input
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                onKeyDown={(e) => e.key === "Enter" && handleSearch()}
                placeholder="Search Worker, Permit..."
                className="border rounded-lg px-3 py-2 w-72"
            />

            <button
                onClick={handleSearch}
                className="bg-blue-600 text-white px-4 rounded-lg hover:bg-blue-700"
            >
                Search
            </button>

        </div>

    </div>

</div>
<div className="rounded-xl border bg-white p-4 shadow">

    <div className="flex gap-8 flex-wrap">

        <span>🔵 Worker</span>

        <span>🟠 Permit</span>

        <span>🟢 Machine</span>

        <span>🔴 Sensor</span>

        <span>🟣 Maintenance</span>

        <span>🚨 Incident</span>

        <span>🤖 AI Decision</span>

    </div>

</div>
            {/* Graph */}
<div className="flex justify-end gap-3 mb-3">

    <button
        onClick={handleResetView}
        className="rounded-lg bg-gray-200 px-4 py-2 hover:bg-gray-300"
    >
        Reset View
    </button>

    <button
        onClick={handleFullscreen}
        className="rounded-lg bg-indigo-600 text-white px-4 py-2 hover:bg-indigo-700"
    >
        Fullscreen
    </button>

    <button
        onClick={exportGraph}
        className="rounded-lg bg-green-600 text-white px-4 py-2 hover:bg-green-700"
    >
        Export
    </button>

</div>
            <div className="grid grid-cols-4 gap-6 h-[78vh]">

                <div
    ref={reactFlowWrapper}
    className="col-span-3 rounded-xl border bg-white shadow-2xl overflow-hidden"
>

                    <ReactFlow
                        nodes={nodes.map((node) => ({
    ...node,
    style: {
        ...node.style,
        boxShadow:
            selectedNode === node.id
                ? "0 0 25px rgba(59,130,246,0.9)"
                : undefined,
        transform:
            selectedNode === node.id
                ? "scale(1.08)"
                : "scale(1)",
        transition: "all 0.25s ease",
    },
}))}
                        edges={edges}
                        onInit={setFlowInstance}
                        fitView
                        fitViewOptions={{
                            padding: 0.25
                        }}
                       onNodeClick={(_, node) => {
    setSelectedNode(node.id);

    flowInstance?.setCenter(
        node.position.x,
        node.position.y,
        {
            zoom: 1.3,
            duration: 800,
        }
    );
}}
                    >

                        <MiniMap
    zoomable
    pannable
    nodeStrokeWidth={3}
/>

                        <Controls
    showZoom
    showInteractive
    showFitView
/>

                      <Background
    gap={20}
    size={1.5}
/>

                    </ReactFlow>

                </div>

                {/* Right Side Details */}

                <div className="col-span-1">

                    <GraphDetails
                        node={selectedNode}
                    />

                </div>

            </div>

            {/* Statistics */}

            <div className="rounded-xl border bg-white p-6 shadow-lg">

                <h2 className="text-2xl font-bold mb-6">
                    Knowledge Graph Statistics
                </h2>

                <div className="grid grid-cols-4 gap-5">

                    <div className="rounded-xl bg-blue-50 p-5 shadow hover:shadow-lg transition">

                        <p className="text-gray-500">
                            Connected Assets
                        </p>

                        <h3 className="text-5xl font-extrabold text-blue-700 mt-3">
                            7
                        </h3>

                    </div>

                    <div className="rounded-xl border border-red-200 bg-red-50 p-5 shadow">

                        <p className="text-gray-500">
                            Active Risks
                        </p>

                        <h3 className="text-4xl font-bold text-red-600 mt-3">
                            4
                        </h3>

                    </div>

                    <div className="rounded-xl border border-green-200 bg-green-50 p-5 shadow">

                        <p className="text-gray-500">
                            AI Confidence
                        </p>

                        <h3 className="text-4xl font-bold text-green-600 mt-3">
                            96%
                        </h3>

                    </div>

                    <div className="rounded-lg bg-purple-50 p-5">

                        <p className="text-gray-500">
                            Relationships
                        </p>

                        <h3 className="text-4xl font-bold text-purple-700 mt-3">
                            8
                        </h3>

                    </div>

                </div>

            </div>

            {/* AI Context Summary */}

            <div className="rounded-xl border bg-white p-6 shadow-lg">

                <h2 className="text-2xl font-bold mb-5">
                    AI Context Summary
                </h2>
                <div className="mb-6 flex flex-wrap items-center gap-3">

        <span className="rounded-full bg-green-100 px-4 py-2 text-sm font-semibold text-green-700">
            AI Confidence: 96%
        </span>

        <span className="rounded-full bg-red-100 px-4 py-2 text-sm font-semibold text-red-700">
            Risk Level: Critical
        </span>

        <span className="rounded-full bg-blue-100 px-4 py-2 text-sm font-semibold text-blue-700">
            Status: Active Investigation
        </span>

    </div>

                <div className="space-y-4 text-gray-700">

                    <p>
                        The Context Engine correlated data from IoT sensors,
                        worker tracking, permits and maintenance history
                        to reconstruct the operational situation.
                    </p>

                    <ul className="list-disc ml-6 space-y-2">

                        <li>
                            Worker <strong>W104</strong> entered Zone B while
                            operating with an expired permit.
                        </li>

                        <li>
                            Boiler-02 exceeded the operational temperature
                            threshold and reached <strong>96°C</strong>.
                        </li>

                        <li>
                            Maintenance was overdue by
                            <strong> 12 days</strong>.
                        </li>

                        <li>
                            Temperature sensor continuously reported
                            abnormal readings.
                        </li>

                        <li>
                            The Attention Engine classified this event
                            as <strong>CRITICAL</strong>.
                        </li>

                        <li>
                            The Reasoning Engine estimated a
                            <strong> 96% probability</strong> of
                            equipment failure.
                        </li>

                        <li>
                            The Decision Engine recommended an
                            immediate shutdown and evacuation.
                        </li>

                    </ul>

                </div>

            </div>

            {/* Risk Analysis */}

            <div className="rounded-xl border bg-white p-6 shadow-lg">

                <h2 className="text-2xl font-bold mb-5">
                    Risk Analysis
                </h2>

                <div className="grid grid-cols-2 gap-5">

                    <div className="rounded-lg bg-red-50 p-5">

                        <h3 className="font-semibold text-red-700">
                            Immediate Risks
                        </h3>

                        <ul className="mt-4 list-disc ml-5 space-y-2">

                            <li>Boiler overheating</li>

                            <li>Worker safety risk</li>

                            <li>Permit violation</li>

                            <li>Possible production shutdown</li>

                        </ul>

                    </div>

                    <div className="rounded-lg bg-green-50 p-5">

                        <h3 className="font-semibold text-green-700">
                            Recommended Actions
                        </h3>

                        <ul className="mt-4 list-disc ml-5 space-y-2">

                            <li>Shutdown Boiler-02</li>

                            <li>Notify Shift Supervisor</li>

                            <li>Dispatch Safety Team</li>

                            <li>Schedule Emergency Maintenance</li>

                        </ul>

                    </div>

                </div>

            </div>

            {/* Footer */}

            <div className="rounded-xl bg-slate-900 text-white p-6">

                <div className="flex justify-between items-center">

                    <div>

                        <h3 className="text-xl font-bold">
                            PROJECT_CONTEXT™
                        </h3>

                        <p className="text-slate-300 mt-2">
                            AI-powered Operational Context Engine
                        </p>

                    </div>

                    <div className="text-right">

                        <p className="text-sm text-slate-300">
                            Knowledge Graph Version
                        </p>

                        <p className="text-2xl font-bold">
                            v2.1 Enterprise Edition
                        </p>

                    </div>

                </div>

            </div>

        </div>

    );

}