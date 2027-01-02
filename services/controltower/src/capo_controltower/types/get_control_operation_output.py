"""Generated from Smithy shape ``com.amazonaws.controltower#GetControlOperationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_controltower.errors import DeserializationError

if TYPE_CHECKING:
    import capo_controltower.types.control_operation


class GetControlOperationOutput(TypedDict, closed=True):
    control_operation: "capo_controltower.types.control_operation.ControlOperation"
    """<p>An operation performed by the control.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetControlOperationOutput:
    out: GetControlOperationOutput = {}  # type: ignore[typeddict-item]
    if data.get("controlOperation") is not None:
        import capo_controltower.types.control_operation

        out["control_operation"] = (
            capo_controltower.types.control_operation._deserialize_json(
                data["controlOperation"]
            )
        )
    else:
        raise DeserializationError(
            "GetControlOperationOutput.control_operation required"
        )
    return out
