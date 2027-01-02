"""Generated from Smithy shape ``com.amazonaws.mediatailor#FunctionRef``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediatailor.types.__string


class FunctionRef(TypedDict, closed=True):
    run_condition: NotRequired["capo_mediatailor.types.__string.__string"]
    """<p>An optional expression that evaluates to a boolean. MediaTailor evaluates this expression immediately before running the step, using the accumulated state at that point in the sequence. If the expression evaluates to <code>false</code>, MediaTailor skips the step and moves to the next one. If omitted, the step always runs.</p>"""
    function_id: NotRequired["capo_mediatailor.types.__string.__string"]
    """<p>The identifier of the child function to execute in this step.</p>"""
    alias: NotRequired["capo_mediatailor.types.__string.__string"]
    """<p>An optional alternate name for the function within the executor. If omitted, MediaTailor uses the function identifier.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FunctionRef) -> dict:
    out: dict = {}
    if "run_condition" in value:
        out["RunCondition"] = value["run_condition"]
    if "function_id" in value:
        out["FunctionId"] = value["function_id"]
    if "alias" in value:
        out["Alias"] = value["alias"]
    return out


def _deserialize_json(data: dict) -> FunctionRef:
    out: FunctionRef = {}  # type: ignore[typeddict-item]
    if data.get("RunCondition") is not None:
        out["run_condition"] = data["RunCondition"]
    if data.get("FunctionId") is not None:
        out["function_id"] = data["FunctionId"]
    if data.get("Alias") is not None:
        out["alias"] = data["Alias"]
    return out
