from __future__ import annotations

from typing import Dict, Any


class ValidationError(Exception):
    pass


class DatasetValidator:

    REQUIRED_AI4I_COLUMNS = [

        "Machine ID",
        "Product ID",
        "Type",
        "Air temperature [K]",
        "Process temperature [K]",
        "Rotational speed [rpm]",
        "Torque [Nm]",
        "Tool wear [min]",
        "Machine failure",

    ]

    @classmethod
    def validate_columns(
        cls,
        row: Dict[str, Any],
    ) -> None:

        for column in cls.REQUIRED_AI4I_COLUMNS:

            if column not in row:

                raise ValidationError(
                    f"Missing column '{column}'"
                )

    @staticmethod
    def validate_numeric(
        value: Any,
        field: str,
    ) -> float:

        try:

            return float(value)

        except Exception:

            raise ValidationError(
                f"{field} must be numeric."
            )

    @classmethod
    def validate_ai4i_row(
        cls,
        row: Dict[str, Any],
    ) -> None:

        cls.validate_columns(row)

        cls.validate_numeric(
            row["Air temperature [K]"],
            "Air temperature",
        )

        cls.validate_numeric(
            row["Process temperature [K]"],
            "Process temperature",
        )

        cls.validate_numeric(
            row["Rotational speed [rpm]"],
            "Rotational speed",
        )

        cls.validate_numeric(
            row["Torque [Nm]"],
            "Torque",
        )

        cls.validate_numeric(
            row["Tool wear [min]"],
            "Tool wear",
        )