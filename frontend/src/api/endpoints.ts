const API_ENDPOINTS = {

    dashboard: "/dashboard/",

    context: {
        summary: "/context/dashboard",
        worker: (id: string) => `/context/worker/${id}`,
        machine: (id: string) => `/context/machine/${id}`,
        zone: (id: string) => `/context/zone/${id}`
    },

    incidents: "/incidents",

    machines: "/machines",

    zones: "/zones",

    knowledgeGraph: "/knowledge-graph"

};

export default API_ENDPOINTS;