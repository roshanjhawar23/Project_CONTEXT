import {
    AlertTriangle,
    BrainCircuit,
    Factory,
    ShieldCheck,
    User,
    Workflow
} from "lucide-react";

const ContextExplorer = () => {
    return (
        <div className="space-y-6">

            {/* Header */}

            <div className="rounded-xl border border-border bg-surface p-6 shadow-card">

                <div className="flex items-center gap-4">

                    <BrainCircuit
                        size={34}
                        className="text-primary"
                    />

                    <div>

                        <h1 className="text-3xl font-bold text-text-primary">
                            Context Explorer
                        </h1>

                        <p className="mt-2 text-text-secondary">
                            Explore the complete operational context generated
                            by the AI Context Engine.
                        </p>

                    </div>

                </div>

            </div>

            {/* Summary Cards */}

            <div className="grid gap-6 md:grid-cols-2 xl:grid-cols-4">

                <div className="content-card">

                    <User
                        className="mb-4 text-blue-600"
                        size={30}
                    />

                    <h3 className="font-semibold">
                        Worker Context
                    </h3>

                    <p className="mt-2 text-sm text-text-secondary">
                        Active shift, permits, safety compliance,
                        assigned machines and recent activities.
                    </p>

                </div>

                <div className="content-card">

                    <Factory
                        className="mb-4 text-green-600"
                        size={30}
                    />

                    <h3 className="font-semibold">
                        Machine Context
                    </h3>

                    <p className="mt-2 text-sm text-text-secondary">
                        Current health, maintenance schedule,
                        sensor readings and production status.
                    </p>

                </div>

                <div className="content-card">

                    <Workflow
                        className="mb-4 text-orange-600"
                        size={30}
                    />

                    <h3 className="font-semibold">
                        Zone Context
                    </h3>

                    <p className="mt-2 text-sm text-text-secondary">
                        Equipment, workers, permits,
                        incidents and environmental conditions.
                    </p>

                </div>

                <div className="content-card">

                    <ShieldCheck
                        className="mb-4 text-violet-600"
                        size={30}
                    />

                    <h3 className="font-semibold">
                        Decision Readiness
                    </h3>

                    <p className="mt-2 text-sm text-text-secondary">
                        Overall confidence score before
                        operational decisions are executed.
                    </p>

                </div>

            </div>

            {/* AI Reasoning */}

            <div className="content-card">

                <div className="mb-5 flex items-center gap-3">

                    <BrainCircuit
                        className="text-primary"
                        size={26}
                    />

                    <h2 className="text-xl font-semibold">
                        AI Context Summary
                    </h2>

                </div>

                <div className="space-y-4">

                    <div className="rounded-lg border border-slate-200 p-4">

                        <div className="mb-2 flex items-center gap-2">

                            <AlertTriangle
                                className="text-red-600"
                                size={18}
                            />

                            <h3 className="font-semibold">
                                Operational Risk
                            </h3>

                        </div>

                        <p className="text-sm leading-7 text-text-secondary">

                            Boiler Section has elevated temperature while
                            Maintenance Permit MP-203 is active.
                            AI recommends delaying production restart until
                            inspection is complete.

                        </p>

                    </div>

                    <div className="rounded-lg border border-slate-200 p-4">

                        <div className="mb-2 flex items-center gap-2">

                            <ShieldCheck
                                className="text-green-600"
                                size={18}
                            />

                            <h3 className="font-semibold">
                                Recommendation
                            </h3>

                        </div>

                        <p className="text-sm leading-7 text-text-secondary">

                            Safety conditions remain acceptable for all
                            production areas except the Boiler Section.
                            Recommended action: dispatch maintenance team
                            before resuming operations.

                        </p>

                    </div>

                </div>

            </div>

        </div>
    );
};

export default ContextExplorer;