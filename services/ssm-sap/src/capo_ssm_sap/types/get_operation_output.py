"""Generated from Smithy shape ``com.amazonaws.ssmsap#GetOperationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_sap.types.operation


class GetOperationOutput(TypedDict, closed=True):
    operation: NotRequired["capo_ssm_sap.types.operation.Operation"]
    """<p>Returns the details of an operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetOperationOutput:
    out: GetOperationOutput = {}  # type: ignore[typeddict-item]
    if data.get("Operation") is not None:
        import capo_ssm_sap.types.operation

        out["operation"] = capo_ssm_sap.types.operation._deserialize_json(
            data["Operation"]
        )
    return out
