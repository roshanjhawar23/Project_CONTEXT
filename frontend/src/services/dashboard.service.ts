import axiosInstance from "@/api/axios";
import API_ENDPOINTS from "@/api/endpoints";
import { DashboardResponse } from "@/types/dashboard";

export const getDashboard = async (): Promise<DashboardResponse> => {
    const response = await axiosInstance.get<DashboardResponse>(
        API_ENDPOINTS.dashboard
    );

    return response.data;
};