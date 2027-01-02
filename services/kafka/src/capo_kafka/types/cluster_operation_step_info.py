"""Generated from Smithy shape ``com.amazonaws.kafka#ClusterOperationStepInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string


class ClusterOperationStepInfo(TypedDict, closed=True):
    step_status: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The steps current status.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ClusterOperationStepInfo:
    out: ClusterOperationStepInfo = {}  # type: ignore[typeddict-item]
    if data.get("stepStatus") is not None:
        out["step_status"] = data["stepStatus"]
    return out
