"""Generated from Smithy shape ``com.amazonaws.omics#StartRunBatchResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.batch_arn
    import capo_omics.types.batch_id
    import capo_omics.types.batch_status
    import capo_omics.types.batch_uuid
    import capo_omics.types.tag_map


class StartRunBatchResponse(TypedDict, closed=True):
    id: NotRequired["capo_omics.types.batch_id.BatchId"]
    """<p>The identifier portion of the run batch ARN.</p>"""
    arn: NotRequired["capo_omics.types.batch_arn.BatchArn"]
    """<p>The unique ARN of the run batch.</p>"""
    status: NotRequired["capo_omics.types.batch_status.BatchStatus"]
    """<p>The initial status of the run batch. Returns <code>CREATING</code> while the batch is being initialized.</p>"""
    uuid: NotRequired["capo_omics.types.batch_uuid.BatchUuid"]
    """<p>The universally unique identifier (UUID) for the run batch.</p>"""
    tags: NotRequired["capo_omics.types.tag_map.TagMap"]
    """<p>Amazon Web Services tags associated with the run batch.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartRunBatchResponse:
    out: StartRunBatchResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("uuid") is not None:
        out["uuid"] = data["uuid"]
    if data.get("tags") is not None:
        import capo_omics.types.tag_map

        out["tags"] = capo_omics.types.tag_map._deserialize_json(data["tags"])
    return out
