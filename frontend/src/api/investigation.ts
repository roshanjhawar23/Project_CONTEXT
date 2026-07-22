import axiosInstance from "./axios";
import API_ENDPOINTS from "./endpoints";

export const getMachineContext = async (machineId: string) => {
    const { data } = await axiosInstance.get(
        API_ENDPOINTS.context.machine(machineId)
    );
    return data;
};

export const getMachineReasoning = async (machineId: string) => {
    const { data } = await axiosInstance.get(
        `/reasoning/machine/${machineId}`
    );
    return data;
};

export const getMachineAttention = async (machineId: string) => {
    const { data } = await axiosInstance.get(
        `/attention/machine/${machineId}`
    );
    return data;
};

export const getMachineDecision = async (machineId: string) => {
    const { data } = await axiosInstance.get(
        `/decision/machine/${machineId}`
    );
    return data;
};

export const getMachineFusion = async (machineId: string) => {
    const { data } = await axiosInstance.get(
        `/data-fusion/machine/${machineId}`
    );
    return data;
};