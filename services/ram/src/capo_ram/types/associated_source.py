"""Generated from Smithy shape ``com.amazonaws.ram#AssociatedSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ram.types.date_time
    import capo_ram.types.string


class AssociatedSource(TypedDict, closed=True):
    resource_share_arn: NotRequired["capo_ram.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the resource share that contains the source association.</p>"""
    source_id: NotRequired["capo_ram.types.string.String"]
    """<p>The identifier of the source. This can be an account ID, Amazon Resource Name (ARN), organization ID, or organization path.</p>"""
    source_type: NotRequired["capo_ram.types.string.String"]
    """<p>The type of source.</p>"""
    status: NotRequired["capo_ram.types.string.String"]
    """<p>The current status of the source association.</p>"""
    last_updated_time: NotRequired["capo_ram.types.date_time.DateTime"]
    """<p>The date and time when the source association was last updated.</p>"""
    creation_time: NotRequired["capo_ram.types.date_time.DateTime"]
    """<p>The date and time when the source association was created.</p>"""
    status_message: NotRequired["capo_ram.types.string.String"]
    """<p>A message about the status of the source association.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssociatedSource:
    out: AssociatedSource = {}  # type: ignore[typeddict-item]
    if data.get("resourceShareArn") is not None:
        out["resource_share_arn"] = data["resourceShareArn"]
    if data.get("sourceId") is not None:
        out["source_id"] = data["sourceId"]
    if data.get("sourceType") is not None:
        out["source_type"] = data["sourceType"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("lastUpdatedTime") is not None:
        import capo_ram.types.date_time

        out["last_updated_time"] = capo_ram.types.date_time._deserialize_json(
            data["lastUpdatedTime"]
        )
    if data.get("creationTime") is not None:
        import capo_ram.types.date_time

        out["creation_time"] = capo_ram.types.date_time._deserialize_json(
            data["creationTime"]
        )
    if data.get("statusMessage") is not None:
        out["status_message"] = data["statusMessage"]
    return out
