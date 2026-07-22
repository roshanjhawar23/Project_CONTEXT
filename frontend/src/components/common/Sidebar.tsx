import {
    Activity,
    AlertTriangle,
    Factory,
    GitBranch,
    LayoutDashboard,
    Map,
    Settings,
    Workflow
} from "lucide-react";

import { NavLink } from "react-router-dom";

interface NavigationItem {
    name: string;
    path: string;
    icon: React.ElementType;
}

const navigationItems: NavigationItem[] = [
    {
        name: "Dashboard",
        path: "/dashboard",
        icon: LayoutDashboard
    },
    {
        name: "Context Explorer",
        path: "/context",
        icon: Workflow
    },
    {
        name: "Machines",
        path: "/machines",
        icon: Factory
    },
    {
        name: "Zones",
        path: "/zones",
        icon: Map
    },
    {
        name: "Incidents",
        path: "/incidents",
        icon: AlertTriangle
    },
    {
        name: "Knowledge Graph",
        path: "/knowledge-graph",
        icon: GitBranch
    },
    {
        name: "Settings",
        path: "/settings",
        icon: Settings
    }
];

const Sidebar = () => {
    return (
        <aside className="flex h-screen w-72 flex-col bg-slate-950 text-white shadow-2xl">

            {/* Logo */}

            <div className="flex items-center gap-3 border-b border-slate-800 px-6 py-6">

                <div className="flex h-12 w-12 items-center justify-center rounded-xl bg-blue-600 shadow-lg shadow-blue-600/30">

                    <Activity size={24} />

                </div>

                <div>

                    <h1 className="text-lg font-bold">
                        Project_CONTEXT
                    </h1>

                    <p className="text-xs text-slate-400">
                        Operational Intelligence
                    </p>

                </div>

            </div>

            {/* Navigation */}

            <nav className="flex-1 space-y-3 px-4 py-6">

                {navigationItems.map((item) => {

                    const Icon = item.icon;

                    return (
                        <NavLink
                            key={item.path}
                            to={item.path}
                            className={({ isActive }) =>
    `flex items-center gap-3 rounded-xl px-4 py-3 text-sm font-medium transition-all duration-300
    ${
        isActive
            ? "bg-blue-600 text-white shadow-lg shadow-blue-600/30"
            : "text-slate-300 hover:bg-slate-800 hover:text-white hover:translate-x-1"
    }`
}
                        >
                            <Icon size={20} />

                            <span>{item.name}</span>

                        </NavLink>
                    );
                })}

            </nav>
{/* System Status */}

<div className="mx-4 mb-4 rounded-xl border border-green-900 bg-green-950/50 p-4">

    <div className="flex items-center gap-2">

        <div className="h-3 w-3 rounded-full bg-green-500 animate-pulse">
        </div>

        <span className="text-sm font-semibold text-green-400">
            AI Engine Online
        </span>

    </div>

    <p className="mt-2 text-xs text-slate-400">
        Context monitoring active
    </p>

</div>


{/* Footer */}

<div className="border-t border-slate-800 p-5">

                <p className="text-xs text-slate-400">
                    Version 2.1 Enterprise
                </p>

                <p className="mt-1 text-xs text-slate-500">
                    © 2026 Project_CONTEXT
                </p>

            </div>

        </aside>
    );
};

export default Sidebar;