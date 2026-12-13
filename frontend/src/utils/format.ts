export const formatDate = (iso: string): string =>
    new Date(iso).toLocaleDateString(undefined, { day: "2-digit", month: "short", year: "numeric" });

export const formatDateTime = (iso: string): string =>
    new Date(iso).toLocaleString(undefined, {
        day: "2-digit",
        month: "short",
        hour: "2-digit",
        minute: "2-digit"
    });

export const titleCase = (value: string): string =>
    value
        .toLowerCase()
        .split("_")
        .map((word) => word.charAt(0).toUpperCase() + word.slice(1))
        .join(" ");

export const severityStyle: Record<string, string> = {
    Critical: "border-red-300 bg-red-50 text-red-800",
    High: "border-orange-300 bg-orange-50 text-orange-800",
    Medium: "border-yellow-300 bg-yellow-50 text-yellow-800"
};

export const badgeStyle: Record<string, string> = {
    Critical: "bg-red-100 text-red-700",
    CRITICAL: "bg-red-100 text-red-700",
    Warning: "bg-orange-100 text-orange-700",
    HIGH: "bg-orange-100 text-orange-700",
    Monitoring: "bg-yellow-100 text-yellow-700",
    MEDIUM: "bg-yellow-100 text-yellow-700",
    Healthy: "bg-green-100 text-green-700",
    LOW: "bg-green-100 text-green-700",
    ACTIVE: "bg-green-100 text-green-700",
    MAINTENANCE: "bg-yellow-100 text-yellow-700",
    OFFLINE: "bg-red-100 text-red-700",
    OPEN: "bg-red-100 text-red-700",
    UNDER_INVESTIGATION: "bg-yellow-100 text-yellow-700",
    RESOLVED: "bg-green-100 text-green-700",
    CLOSED: "bg-gray-100 text-gray-700"
};
