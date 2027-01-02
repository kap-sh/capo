"""Generated from Smithy shape ``com.amazonaws.guardduty#CreatePublishingDestinationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.client_token
    import capo_guardduty.types.destination_properties
    import capo_guardduty.types.destination_type
    import capo_guardduty.types.detector_id
    import capo_guardduty.types.tag_map


class CreatePublishingDestinationRequest(TypedDict, closed=True):
    detector_id: "capo_guardduty.types.detector_id.DetectorId"
    """<p>The ID of the GuardDuty detector associated with the publishing destination.</p> <p>To find the <code>detectorId</code> in the current Region, see the Settings page in the GuardDuty console, or run the <a href="https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html">ListDetectors</a> API.</p>"""
    destination_type: NotRequired[
        "capo_guardduty.types.destination_type.DestinationType"
    ]
    """<p>The type of resource for the publishing destination. Currently only Amazon S3 buckets are supported.</p>"""
    destination_properties: NotRequired[
        "capo_guardduty.types.destination_properties.DestinationProperties"
    ]
    """<p>The properties of the publishing destination, including the ARNs for the destination and the KMS key used for encryption.</p>"""
    client_token: NotRequired["capo_guardduty.types.client_token.ClientToken"]
    """<p>The idempotency token for the request.</p>"""
    tags: NotRequired["capo_guardduty.types.tag_map.TagMap"]
    """<p>The tags to be added to a new publishing destination resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreatePublishingDestinationRequest) -> dict:
    out: dict = {}
    if "destination_type" in value:
        import capo_guardduty.types.destination_type

        out["destinationType"] = capo_guardduty.types.destination_type._serialize_json(
            value["destination_type"]
        )
    if "destination_properties" in value:
        import capo_guardduty.types.destination_properties

        out["destinationProperties"] = (
            capo_guardduty.types.destination_properties._serialize_json(
                value["destination_properties"]
            )
        )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "tags" in value:
        import capo_guardduty.types.tag_map

        out["tags"] = capo_guardduty.types.tag_map._serialize_json(value["tags"])
    return out
