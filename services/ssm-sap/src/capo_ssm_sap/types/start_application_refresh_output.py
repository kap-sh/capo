"""Generated from Smithy shape ``com.amazonaws.ssmsap#StartApplicationRefreshOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_sap.types.operation_id


class StartApplicationRefreshOutput(TypedDict, closed=True):
    operation_id: NotRequired["capo_ssm_sap.types.operation_id.OperationId"]
    """<p>The ID of the operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartApplicationRefreshOutput:
    out: StartApplicationRefreshOutput = {}  # type: ignore[typeddict-item]
    if data.get("OperationId") is not None:
        out["operation_id"] = data["OperationId"]
    return out
