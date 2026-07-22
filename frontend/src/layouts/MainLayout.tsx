import { Outlet } from "react-router-dom";

import Sidebar from "@/components/common/Sidebar";
import Header from "@/components/common/Header";

const MainLayout = () => {
    return (
        <div className="flex h-screen w-screen overflow-hidden bg-slate-100">

            {/* Sidebar */}
            <Sidebar />

            {/* Main Content */}
            <div className="flex flex-1 flex-col overflow-hidden bg-slate-100">

                {/* Top Header */}
                <div className="z-20 border-b border-slate-200 bg-white shadow-sm">

    <Header />

</div>

                {/* Page Content */}
                <main className="flex-1 overflow-y-auto bg-slate-100 p-6">

    <div className="mx-auto max-w-[1600px]">

        <Outlet />

    </div>

</main>

            </div>

        </div>
    );
};

export default MainLayout;