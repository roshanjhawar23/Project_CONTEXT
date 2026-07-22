import { BrainCircuit } from "lucide-react";

interface Props {
    confidence: number;
}

const ConfidenceCard = ({ confidence }: Props) => {
    const color =
        confidence >= 90
            ? "bg-green-500"
            : confidence >= 70
            ? "bg-yellow-500"
            : "bg-red-500";

    return (
        <div className="rounded-xl border bg-white p-6 shadow-lg">

            <div className="flex items-center gap-3 mb-5">

                <BrainCircuit className="text-purple-600" />

                <h2 className="text-xl font-bold">
                    AI Confidence
                </h2>

            </div>

            <div className="w-full h-5 rounded-full bg-gray-200 overflow-hidden">

                <div
                    className={`${color} h-full transition-all duration-700`}
                    style={{ width: `${confidence}%` }}
                />

            </div>

            <div className="mt-4 text-center">

                <span className="text-4xl font-bold text-purple-700">
                    {confidence}%
                </span>

            </div>

        </div>
    );
};

export default ConfidenceCard;