"""Generated from Smithy shape ``com.amazonaws.mediaconnect#ListedFlow``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.maintenance
    import capo_mediaconnect.types.source_type
    import capo_mediaconnect.types.status


class ListedFlow(TypedDict, closed=True):
    availability_zone: NotRequired["str"]
    """<p> The Availability Zone that the flow was created in.</p>"""
    description: NotRequired["str"]
    """<p> A description of the flow.</p>"""
    flow_arn: NotRequired["str"]
    """<p> The ARN of the flow.</p>"""
    name: NotRequired["str"]
    """<p> The name of the flow.</p>"""
    source_type: NotRequired["capo_mediaconnect.types.source_type.SourceType"]
    """<p> The type of source. This value is either owned (originated somewhere other than an MediaConnect flow owned by another Amazon Web Services account) or entitled (originated at a MediaConnect flow owned by another Amazon Web Services account).</p>"""
    status: NotRequired["capo_mediaconnect.types.status.Status"]
    """<p> The current status of the flow.</p>"""
    maintenance: NotRequired["capo_mediaconnect.types.maintenance.Maintenance"]
    """<p> The maintenance settings for the flow. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListedFlow:
    out: ListedFlow = {}  # type: ignore[typeddict-item]
    if data.get("availabilityZone") is not None:
        out["availability_zone"] = data["availabilityZone"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("flowArn") is not None:
        out["flow_arn"] = data["flowArn"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("sourceType") is not None:
        import capo_mediaconnect.types.source_type

        out["source_type"] = capo_mediaconnect.types.source_type._deserialize_json(
            data["sourceType"]
        )
    if data.get("status") is not None:
        import capo_mediaconnect.types.status

        out["status"] = capo_mediaconnect.types.status._deserialize_json(data["status"])
    if data.get("maintenance") is not None:
        import capo_mediaconnect.types.maintenance

        out["maintenance"] = capo_mediaconnect.types.maintenance._deserialize_json(
            data["maintenance"]
        )
    return out
