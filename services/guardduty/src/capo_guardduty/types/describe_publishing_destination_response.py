"""Generated from Smithy shape ``com.amazonaws.guardduty#DescribePublishingDestinationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.destination_properties
    import capo_guardduty.types.destination_type
    import capo_guardduty.types.long
    import capo_guardduty.types.publishing_status
    import capo_guardduty.types.string
    import capo_guardduty.types.tag_map


class DescribePublishingDestinationResponse(TypedDict, closed=True):
    destination_id: NotRequired["capo_guardduty.types.string.String"]
    """<p>The ID of the publishing destination.</p>"""
    destination_type: NotRequired[
        "capo_guardduty.types.destination_type.DestinationType"
    ]
    """<p>The type of publishing destination. Currently, only Amazon S3 buckets are supported.</p>"""
    status: NotRequired["capo_guardduty.types.publishing_status.PublishingStatus"]
    """<p>The status of the publishing destination.</p>"""
    publishing_failure_start_timestamp: NotRequired["capo_guardduty.types.long.Long"]
    """<p>The time, in epoch millisecond format, at which GuardDuty was first unable to publish findings to the destination.</p>"""
    destination_properties: NotRequired[
        "capo_guardduty.types.destination_properties.DestinationProperties"
    ]
    """<p>A <code>DestinationProperties</code> object that includes the <code>DestinationArn</code> and <code>KmsKeyArn</code> of the publishing destination.</p>"""
    tags: NotRequired["capo_guardduty.types.tag_map.TagMap"]
    """<p>The tags of the publishing destination resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribePublishingDestinationResponse:
    out: DescribePublishingDestinationResponse = {}  # type: ignore[typeddict-item]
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
    if data.get("publishingFailureStartTimestamp") is not None:
        out["publishing_failure_start_timestamp"] = data[
            "publishingFailureStartTimestamp"
        ]
    if data.get("destinationProperties") is not None:
        import capo_guardduty.types.destination_properties

        out["destination_properties"] = (
            capo_guardduty.types.destination_properties._deserialize_json(
                data["destinationProperties"]
            )
        )
    if data.get("tags") is not None:
        import capo_guardduty.types.tag_map

        out["tags"] = capo_guardduty.types.tag_map._deserialize_json(data["tags"])
    return out
