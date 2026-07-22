import {
    Bell,
    CheckCircle2,
    Database,
    Globe,
    Moon,
    Server,
    Shield,
    User,
    Wifi
} from "lucide-react";

const Settings = () => {
    return (
        <div className="space-y-6">

            {/* Header */}

            <div className="rounded-xl border border-border bg-surface p-6 shadow-card">

                <div className="flex items-center gap-4">

                    <Shield
                        className="text-primary"
                        size={34}
                    />

                    <div>

                        <h1 className="text-3xl font-bold text-text-primary">
                            Settings
                        </h1>

                        <p className="mt-2 text-text-secondary">
                            Configure application preferences and monitor system health.
                        </p>

                    </div>

                </div>

            </div>

            {/* Settings Grid */}

            <div className="grid gap-6 lg:grid-cols-2">

                {/* Profile */}

                <div className="rounded-xl border border-border bg-surface p-6 shadow-card">

                    <div className="mb-5 flex items-center gap-3">

                        <User className="text-primary" />

                        <h2 className="text-xl font-semibold">
                            User Profile
                        </h2>

                    </div>

                    <div className="space-y-4">

                        <div>
                            <label className="text-sm font-medium">
                                Name
                            </label>

                            <input
                                value="Administrator"
                                readOnly
                                className="mt-1 w-full rounded-lg border p-3"
                            />
                        </div>

                        <div>
                            <label className="text-sm font-medium">
                                Role
                            </label>

                            <input
                                value="Plant Administrator"
                                readOnly
                                className="mt-1 w-full rounded-lg border p-3"
                            />
                        </div>

                    </div>

                </div>

                {/* Notifications */}

                <div className="rounded-xl border border-border bg-surface p-6 shadow-card">

                    <div className="mb-5 flex items-center gap-3">

                        <Bell className="text-primary" />

                        <h2 className="text-xl font-semibold">
                            Notifications
                        </h2>

                    </div>

                    <div className="space-y-4">

                        <label className="flex items-center justify-between">

                            <span>Email Alerts</span>

                            <input type="checkbox" defaultChecked />

                        </label>

                        <label className="flex items-center justify-between">

                            <span>Critical Incident Alerts</span>

                            <input type="checkbox" defaultChecked />

                        </label>

                        <label className="flex items-center justify-between">

                            <span>Maintenance Notifications</span>

                            <input type="checkbox" defaultChecked />

                        </label>

                    </div>

                </div>

                {/* Backend */}

                <div className="rounded-xl border border-border bg-surface p-6 shadow-card">

                    <div className="mb-5 flex items-center gap-3">

                        <Server className="text-primary" />

                        <h2 className="text-xl font-semibold">
                            Backend Configuration
                        </h2>

                    </div>

                    <div className="space-y-4">

                        <div>

                            <label className="text-sm font-medium">
                                API URL
                            </label>

                            <input
                                value="http://localhost:8000"
                                readOnly
                                className="mt-1 w-full rounded-lg border p-3"
                            />

                        </div>

                        <div className="flex items-center gap-3 rounded-lg bg-green-50 p-4">

                            <CheckCircle2
                                className="text-green-600"
                            />

                            <span className="text-green-700">

                                Backend Connected

                            </span>

                        </div>

                    </div>

                </div>

                {/* System */}

                <div className="rounded-xl border border-border bg-surface p-6 shadow-card">

                    <div className="mb-5 flex items-center gap-3">

                        <Database className="text-primary" />

                        <h2 className="text-xl font-semibold">
                            System Information
                        </h2>

                    </div>

                    <div className="space-y-3">

                        <div className="flex justify-between">

                            <span>Application</span>

                            <strong>Operational Context Engine</strong>

                        </div>

                        <div className="flex justify-between">

                            <span>Version</span>

                            <strong>1.0.0</strong>

                        </div>

                        <div className="flex justify-between">

                            <span>Database</span>

                            <strong>PostgreSQL</strong>

                        </div>

                        <div className="flex justify-between">

                            <span>Knowledge Graph</span>

                            <strong>Neo4j</strong>

                        </div>

                    </div>

                </div>

            </div>

            {/* Services */}

            <div className="rounded-xl border border-border bg-surface p-6 shadow-card">

                <div className="mb-6 flex items-center gap-3">

                    <Wifi
                        className="text-primary"
                    />

                    <h2 className="text-xl font-semibold">
                        Service Status
                    </h2>

                </div>

                <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">

                    <div className="rounded-lg bg-green-50 p-4">

                        <Server className="mb-3 text-green-600" />

                        <h3 className="font-semibold">
                            FastAPI
                        </h3>

                        <p className="text-sm text-green-700">
                            Healthy
                        </p>

                    </div>

                    <div className="rounded-lg bg-green-50 p-4">

                        <Database className="mb-3 text-green-600" />

                        <h3 className="font-semibold">
                            PostgreSQL
                        </h3>

                        <p className="text-sm text-green-700">
                            Healthy
                        </p>

                    </div>

                    <div className="rounded-lg bg-green-50 p-4">

                        <Globe className="mb-3 text-green-600" />

                        <h3 className="font-semibold">
                            Neo4j
                        </h3>

                        <p className="text-sm text-green-700">
                            Healthy
                        </p>

                    </div>

                    <div className="rounded-lg bg-green-50 p-4">

                        <Moon className="mb-3 text-green-600" />

                        <h3 className="font-semibold">
                            AI Context Engine
                        </h3>

                        <p className="text-sm text-green-700">
                            Running
                        </p>

                    </div>

                </div>

            </div>

        </div>
    );
};

export default Settings;