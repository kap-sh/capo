"""Generated from Smithy shape ``com.amazonaws.athena#GetCalculationExecutionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_athena.types.calculation_execution_id


class GetCalculationExecutionRequest(TypedDict, closed=True):
    calculation_execution_id: (
        "capo_athena.types.calculation_execution_id.CalculationExecutionId"
    )
    """<p>The calculation execution UUID.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetCalculationExecutionRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetCalculationExecutionRequest:
    out: GetCalculationExecutionRequest = {}  # type: ignore[typeddict-item]
    if data.get("CalculationExecutionId") is not None:
        out["calculation_execution_id"] = data["CalculationExecutionId"]
    else:
        out["calculation_execution_id"] = ""
    return out
