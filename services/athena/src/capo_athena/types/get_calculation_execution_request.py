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
def _serialize_json(value: GetCalculationExecutionRequest) -> dict:
    out: dict = {}
    return out
