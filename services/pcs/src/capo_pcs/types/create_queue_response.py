"""Generated from Smithy shape ``com.amazonaws.pcs#CreateQueueResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pcs.types.queue


class CreateQueueResponse(TypedDict, closed=True):
    queue: NotRequired["capo_pcs.types.queue.Queue"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CreateQueueResponse:
    out: CreateQueueResponse = {}  # type: ignore[typeddict-item]
    if data.get("queue") is not None:
        import capo_pcs.types.queue

        out["queue"] = capo_pcs.types.queue._deserialize_aws_json_1_0(data["queue"])
    return out
