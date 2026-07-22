import { Link } from "react-router-dom";

const NotFound = () => {
    return (
        <div className="flex min-h-screen items-center justify-center">
            <div className="text-center">
                <h1 className="text-6xl font-bold">404</h1>

                <p className="mt-4 text-gray-600">
                    Page Not Found
                </p>

                <Link
                    to="/dashboard"
                    className="mt-6 inline-block rounded-lg bg-blue-600 px-6 py-3 text-white"
                >
                    Go to Dashboard
                </Link>
            </div>
        </div>
    );
};

export default NotFound;