import { LoaderCircle } from "lucide-react";

interface LoadingSpinnerProps {
    text?: string;
}

const LoadingSpinner = ({
    text = "Loading..."
}: LoadingSpinnerProps) => {

    return (
        <div className="flex h-full min-h-[300px] flex-col items-center justify-center gap-4">

            <div className="rounded-full bg-blue-100 p-4">

                <LoaderCircle
                    size={40}
                    className="animate-spin text-blue-600"
                />

            </div>


            <p className="text-sm font-semibold text-gray-600">
                {text}
            </p>

        </div>
    );
};

export default LoadingSpinner;