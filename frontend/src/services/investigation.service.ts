import axiosInstance from "@/services/axios";

export const InvestigationService = {
    async getMachineContext(machineId: number) {
        const { data } = await axiosInstance.get(`/context/machine/${machineId}`);
        return data;
    },

    async getMachineReasoning(machineId: number) {
        const { data } = await axiosInstance.get(`/reasoning/machine/${machineId}`);
        return data;
    },

    async getMachineAttention(machineId: number) {
        const { data } = await axiosInstance.get(`/attention/machine/${machineId}`);
        return data;
    },

    async getMachineDecision(machineId: number) {
        const { data } = await axiosInstance.get(`/decision/machine/${machineId}`);
        return data;
    },

    async getMachineFusion(machineId: number) {
        const { data } = await axiosInstance.get(`/data-fusion/machine/${machineId}`);
        return data;
    }
};