"""Generated from Smithy shape ``com.amazonaws.athena#CalculationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.calculation_execution_id
    import capo_athena.types.calculation_status
    import capo_athena.types.description_string


class CalculationSummary(TypedDict, closed=True):
    calculation_execution_id: NotRequired[
        "capo_athena.types.calculation_execution_id.CalculationExecutionId"
    ]
    """<p>The calculation execution UUID.</p>"""
    description: NotRequired["capo_athena.types.description_string.DescriptionString"]
    """<p>A description of the calculation.</p>"""
    status: NotRequired["capo_athena.types.calculation_status.CalculationStatus"]
    """<p>Contains information about the status of the calculation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CalculationSummary:
    out: CalculationSummary = {}  # type: ignore[typeddict-item]
    if data.get("CalculationExecutionId") is not None:
        out["calculation_execution_id"] = data["CalculationExecutionId"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Status") is not None:
        import capo_athena.types.calculation_status

        out["status"] = capo_athena.types.calculation_status._deserialize_json(
            data["Status"]
        )
    return out
