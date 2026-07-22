export interface SystemHealth {
    system: string;
    status: "Healthy" | "Monitoring" | "Warning" | "Critical";
}

export interface AIInsight {
    id: number;
    title: string;
    description: string;
    severity: "Low" | "Medium" | "High";
}

export interface MetricData {
    name: string;
    utilization: number;
    safety: number;
}

export interface Incident {
    id: string;
    severity: "Low" | "Medium" | "High";
    location: string;
    status: "Open" | "Investigating" | "Resolved";
    timestamp: string;
    assignedTeam: string;
}

export interface DashboardResponse {
    workers: number;
    machines: number;
    zones: number;
    permits: number;
    alerts: number;
    incidents: number;

    system_health: SystemHealth[];

    insights: AIInsight[];

    metrics: MetricData[];

    recent_incidents: Incident[];
}