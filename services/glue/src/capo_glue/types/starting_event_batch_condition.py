"""Generated from Smithy shape ``com.amazonaws.glue#StartingEventBatchCondition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.nullable_integer


class StartingEventBatchCondition(TypedDict, closed=True):
    batch_size: NotRequired["capo_glue.types.nullable_integer.NullableInteger"]
    """<p>Number of events in the batch.</p>"""
    batch_window: NotRequired["capo_glue.types.nullable_integer.NullableInteger"]
    """<p>Duration of the batch window in seconds.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StartingEventBatchCondition:
    out: StartingEventBatchCondition = {}  # type: ignore[typeddict-item]
    if data.get("BatchSize") is not None:
        out["batch_size"] = data["BatchSize"]
    if data.get("BatchWindow") is not None:
        out["batch_window"] = data["BatchWindow"]
    return out
