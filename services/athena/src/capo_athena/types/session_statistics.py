"""Generated from Smithy shape ``com.amazonaws.athena#SessionStatistics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.long


class SessionStatistics(TypedDict, closed=True):
    dpu_execution_in_millis: NotRequired["capo_athena.types.long.Long"]
    """<p>The data processing unit execution time for a session in milliseconds.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: SessionStatistics) -> dict:
    out: dict = {}
    if "dpu_execution_in_millis" in value:
        out["DpuExecutionInMillis"] = value["dpu_execution_in_millis"]
    return out


def deserialize_json(data: dict) -> SessionStatistics:
    out: SessionStatistics = {}  # type: ignore[typeddict-item]
    if data.get("DpuExecutionInMillis") is not None:
        out["dpu_execution_in_millis"] = data["DpuExecutionInMillis"]
    return out
