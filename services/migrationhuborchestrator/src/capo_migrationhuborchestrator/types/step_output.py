"""Generated from Smithy shape ``com.amazonaws.migrationhuborchestrator#StepOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhuborchestrator.types.data_type


class StepOutput(TypedDict, closed=True):
    name: NotRequired["str"]
    """<p>The name of the step.</p>"""
    data_type: NotRequired["capo_migrationhuborchestrator.types.data_type.DataType"]
    """<p>The data type of the step output.</p>"""
    required: NotRequired["bool"]
    """<p>Determine if an output is required from a step.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StepOutput:
    out: StepOutput = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("dataType") is not None:
        out["data_type"] = data["dataType"]
    if data.get("required") is not None:
        out["required"] = data["required"]
    return out
