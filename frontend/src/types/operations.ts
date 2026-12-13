export type Severity = "Critical" | "High" | "Medium";

export interface SensorView {
    type: string;
    reading: number;
    unit: string;
    status: string;
    limit: number | null;
    over_limit: boolean;
}

export interface MachineView {
    machine_id: number;
    machine_code: string;
    name: string;
    category: string;
    manufacturer: string;
    status: "ACTIVE" | "MAINTENANCE" | "OFFLINE";
    zone_name: string;
    last_service: string;
    next_service: string;
    service_overdue: boolean;
    open_maintenance: number;
    overdue_maintenance: number;
    health: number;
    sensors: SensorView[];
}

export interface Finding {
    id: string;
    rule: string;
    severity: Severity;
    zone: string;
    title: string;
    description: string;
    evidence: string[];
}

export interface ZoneView {
    zone_id: number;
    zone_name: string;
    building: string;
    floor: string;
    risk_level: "LOW" | "MEDIUM" | "HIGH" | "CRITICAL";
    workers: number;
    machines: number;
    active_permits: number;
    open_incidents: number;
    status: "Healthy" | "Monitoring" | "Warning" | "Critical";
    safety: number;
    findings: Finding[];
}

export interface IncidentView {
    incident_id: number;
    code: string;
    title: string;
    description: string;
    severity: "LOW" | "MEDIUM" | "HIGH" | "CRITICAL";
    status: "OPEN" | "UNDER_INVESTIGATION" | "RESOLVED" | "CLOSED";
    occurred_at: string;
    zone_name: string;
    reported_by: string;
    team: string;
}

export interface Investigation {
    incident: IncidentView;
    zone: { zone_name: string; building: string; floor: string; risk_level: string };
    reported_by: { name: string; designation: string; department: string };
    summary: string;
    findings: Finding[];
    permits: {
        permit_id: number;
        permit_number: string;
        permit_type: string;
        status: string;
        description: string;
        issued_at: string;
        expires_at: string;
    }[];
    machines: {
        machine_id: number;
        machine_code: string;
        name: string;
        status: string;
        sensors: SensorView[];
    }[];
    workers_in_zone: { worker_id: number; name: string; designation: string }[];
    timeline: { time: string; kind: "incident" | "permit" | "maintenance"; title: string; detail: string }[];
}

export interface GraphNode {
    id: string;
    type: "zone" | "machine" | "sensor" | "worker" | "permit" | "incident";
    label: string;
    properties: Record<string, string>;
    alert: boolean;
}

export interface GraphEdge {
    id: string;
    source: string;
    target: string;
    label: string;
}

export interface GraphData {
    nodes: GraphNode[];
    edges: GraphEdge[];
}

export interface ZoneContext {
    zone: { zone_id: number; zone_name: string; building: string; floor: string; risk_level: string };
    workers: { worker_id: number; name: string; designation: string; department: string }[];
    permits: { permit_id: number; permit_number: string; permit_type: string; status: string; description: string }[];
    incidents: { incident_id: number; title: string; severity: string; status: string }[];
}
