import { Navigate, Route, Routes } from "react-router-dom";

import MainLayout from "@/layouts/MainLayout";

import Dashboard from "@/pages/Dashboard";
import ContextExplorer from "@/pages/ContextExplorer";
import Machines from "@/pages/Machines";
import Zones from "@/pages/Zones";
import Incidents from "@/pages/Incidents";
import IncidentInvestigation from "@/pages/IncidentInvestigation";
import KnowledgeGraph from "@/pages/KnowledgeGraph";
import Settings from "@/pages/Settings";
import NotFound from "@/pages/NotFound";

const AppRoutes = () => {
    return (
        <Routes>

            <Route element={<MainLayout />}>

                {/* Default Route */}
                <Route
                    path="/"
                    element={<Navigate to="/dashboard" replace />}
                />

                {/* Dashboard */}
                <Route
                    path="/dashboard"
                    element={<Dashboard />}
                />

                {/* Context Explorer */}
                <Route
                    path="/context"
                    element={<ContextExplorer />}
                />

                {/* Machines */}
                <Route
                    path="/machines"
                    element={<Machines />}
                />

                {/* Zones */}
                <Route
                    path="/zones"
                    element={<Zones />}
                />

                {/* Incidents */}
                <Route
                    path="/incidents"
                    element={<Incidents />}
                />

                {/* AI Investigation Page */}
                <Route
                    path="/incidents/:incidentId"
                    element={<IncidentInvestigation />}
                />

                {/* Knowledge Graph */}
                <Route
                    path="/knowledge-graph"
                    element={<KnowledgeGraph />}
                />

                {/* Settings */}
                <Route
                    path="/settings"
                    element={<Settings />}
                />

            </Route>

            {/* 404 */}
            <Route
                path="*"
                element={<NotFound />}
            />

        </Routes>
    );
};

export default AppRoutes;