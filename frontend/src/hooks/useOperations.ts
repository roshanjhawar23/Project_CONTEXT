import { useQuery } from "@tanstack/react-query";

import {
    getGraph,
    getIncidents,
    getInvestigation,
    getMachines,
    getZoneContext,
    getZones
} from "@/services/operations.service";

export const useMachines = () => useQuery({ queryKey: ["machines"], queryFn: getMachines });
export const useZones = () => useQuery({ queryKey: ["zones"], queryFn: getZones });
export const useIncidents = () => useQuery({ queryKey: ["incidents"], queryFn: getIncidents });
export const useGraph = () => useQuery({ queryKey: ["graph"], queryFn: getGraph });

export const useInvestigation = (id: number) =>
    useQuery({ queryKey: ["investigation", id], queryFn: () => getInvestigation(id), enabled: id > 0 });

export const useZoneContext = (id: number | null) =>
    useQuery({
        queryKey: ["zone-context", id],
        queryFn: () => getZoneContext(id as number),
        enabled: id !== null
    });
