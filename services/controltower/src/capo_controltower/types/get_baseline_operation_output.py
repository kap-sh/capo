"""Generated from Smithy shape ``com.amazonaws.controltower#GetBaselineOperationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_controltower.errors import DeserializationError

if TYPE_CHECKING:
    import capo_controltower.types.baseline_operation


class GetBaselineOperationOutput(TypedDict, closed=True):
    baseline_operation: "capo_controltower.types.baseline_operation.BaselineOperation"
    """<p>A <code>baselineOperation</code> object that shows information about the specified operation ID.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetBaselineOperationOutput:
    out: GetBaselineOperationOutput = {}  # type: ignore[typeddict-item]
    if data.get("baselineOperation") is not None:
        import capo_controltower.types.baseline_operation

        out["baseline_operation"] = (
            capo_controltower.types.baseline_operation._deserialize_json(
                data["baselineOperation"]
            )
        )
    else:
        raise DeserializationError(
            "GetBaselineOperationOutput.baseline_operation required"
        )
    return out
