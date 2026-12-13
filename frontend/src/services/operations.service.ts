import axiosInstance from "@/api/axios";
import type {
    GraphData,
    IncidentView,
    Investigation,
    MachineView,
    ZoneContext,
    ZoneView
} from "@/types/operations";

const get = async <T>(url: string): Promise<T> => (await axiosInstance.get<T>(url)).data;

export const getMachines = () => get<MachineView[]>("/machines/");
export const getZones = () => get<ZoneView[]>("/zones/");
export const getIncidents = () => get<IncidentView[]>("/incidents/");
export const getInvestigation = (id: number) => get<Investigation>(`/incidents/${id}/investigation`);
export const getGraph = () => get<GraphData>("/context/graph");
export const getZoneContext = (id: number) => get<ZoneContext>(`/context/zone/${id}`);
