"""Generated from Smithy shape ``com.amazonaws.ssmsap#GetOperationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ssm_sap.types.operation_id


class GetOperationInput(TypedDict, closed=True):
    operation_id: "capo_ssm_sap.types.operation_id.OperationId"
    """<p>The ID of the operation.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetOperationInput) -> dict:
    out: dict = {}
    out["OperationId"] = value["operation_id"]
    return out
