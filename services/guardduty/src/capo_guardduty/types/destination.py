"""Generated from Smithy shape ``com.amazonaws.guardduty#Destination``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.destination_type
    import capo_guardduty.types.publishing_status
    import capo_guardduty.types.string


class Destination(TypedDict, closed=True):
    destination_id: NotRequired["capo_guardduty.types.string.String"]
    """<p>The unique ID of the publishing destination.</p>"""
    destination_type: NotRequired[
        "capo_guardduty.types.destination_type.DestinationType"
    ]
    """<p>The type of resource used for the publishing destination. Currently, only Amazon S3 buckets are supported.</p>"""
    status: NotRequired["capo_guardduty.types.publishing_status.PublishingStatus"]
    """<p>The status of the publishing destination.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Destination:
    out: Destination = {}  # type: ignore[typeddict-item]
    if data.get("destinationId") is not None:
        out["destination_id"] = data["destinationId"]
    if data.get("destinationType") is not None:
        import capo_guardduty.types.destination_type

        out["destination_type"] = (
            capo_guardduty.types.destination_type._deserialize_json(
                data["destinationType"]
            )
        )
    if data.get("status") is not None:
        import capo_guardduty.types.publishing_status

        out["status"] = capo_guardduty.types.publishing_status._deserialize_json(
            data["status"]
        )
    return out
