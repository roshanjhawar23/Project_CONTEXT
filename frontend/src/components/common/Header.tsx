import {
    Bell,
    CalendarDays,
    UserCircle
} from "lucide-react";

import { useLocation } from "react-router-dom";

const pageTitles: Record<string, string> = {
    "/dashboard": "Dashboard",
    "/context": "Context Explorer",
    "/machines": "Machines",
    "/zones": "Zones",
    "/incidents": "Incidents",
    "/knowledge-graph": "Knowledge Graph",
    "/settings": "Settings"
};

const Header = () => {

    const location = useLocation();

    const currentTitle =
        pageTitles[location.pathname] ?? "Project_CONTEXT";

    const currentDate = new Intl.DateTimeFormat("en-IN", {
        weekday: "long",
        day: "2-digit",
        month: "long",
        year: "numeric"
    }).format(new Date());

    return (

        <header className="flex h-20 items-center justify-between border-b border-slate-200 bg-white px-8 shadow-sm">

            {/* Left */}

            <div>

                <h1 className="text-3xl font-extrabold tracking-tight text-slate-900">
                    {currentTitle}
                </h1>

                <div className="mt-2 flex items-center gap-2 text-sm text-gray-500">

                    <CalendarDays size={16} />

                    <span>{currentDate}</span>

                </div>

            </div>

            {/* Right */}

            <div className="flex items-center gap-6">

                {/* Backend Status */}

                <div className="flex items-center gap-3 rounded-xl border border-green-200 bg-green-50 px-4 py-2">

    <div className="relative">

        <div className="h-3 w-3 rounded-full bg-green-500 animate-pulse">
        </div>

    </div>

    <div>

        <p className="text-sm font-bold text-green-700">
            AI Engine Online
        </p>

        <p className="text-xs text-green-600">
            Real-time monitoring active
        </p>

    </div>

</div>

                {/* Notifications */}
<button
    className="relative rounded-xl p-3 transition hover:bg-slate-100"
                    aria-label="Notifications"
                >
                    <Bell size={22} />
                    <span className="absolute right-2 top-2 h-2 w-2 rounded-full bg-red-500">
</span>
                </button>

                {/* User */}

                <div className="flex items-center gap-3 rounded-xl bg-slate-50 px-4 py-2">

                    <UserCircle
    size={42}
    className="text-blue-600"
/>

                    <div>

                        <p className="text-sm font-semibold text-text-primary">
                            Administrator
                        </p>

                        <p className="text-xs text-text-secondary">
                            Industrial Control Room
                        </p>

                    </div>

                </div>

            </div>

        </header>

    );
};

export default Header;