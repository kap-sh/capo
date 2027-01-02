"""Generated from Smithy shape ``com.amazonaws.mediaconnect#MediaConnectFlowRouterOutputConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_mediaconnect.errors import DeserializationError

if TYPE_CHECKING:
    import capo_mediaconnect.types.flow_arn
    import capo_mediaconnect.types.flow_source_arn
    import capo_mediaconnect.types.flow_transit_encryption


class MediaConnectFlowRouterOutputConfiguration(TypedDict, closed=True):
    flow_arn: NotRequired["capo_mediaconnect.types.flow_arn.FlowArn"]
    """<p>The ARN of the flow to connect to this router output.</p>"""
    flow_source_arn: NotRequired[
        "capo_mediaconnect.types.flow_source_arn.FlowSourceArn"
    ]
    """<p>The ARN of the flow source to connect to this router output.</p>"""
    destination_transit_encryption: (
        "capo_mediaconnect.types.flow_transit_encryption.FlowTransitEncryption"
    )
    """<p>The encryption configuration for the flow destination when connected to this router output.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MediaConnectFlowRouterOutputConfiguration) -> dict:
    out: dict = {}
    if "flow_arn" in value:
        out["flowArn"] = value["flow_arn"]
    if "flow_source_arn" in value:
        out["flowSourceArn"] = value["flow_source_arn"]
    import capo_mediaconnect.types.flow_transit_encryption

    out["destinationTransitEncryption"] = (
        capo_mediaconnect.types.flow_transit_encryption._serialize_json(
            value["destination_transit_encryption"]
        )
    )
    return out


def _deserialize_json(data: dict) -> MediaConnectFlowRouterOutputConfiguration:
    out: MediaConnectFlowRouterOutputConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("flowArn") is not None:
        out["flow_arn"] = data["flowArn"]
    if data.get("flowSourceArn") is not None:
        out["flow_source_arn"] = data["flowSourceArn"]
    if data.get("destinationTransitEncryption") is not None:
        import capo_mediaconnect.types.flow_transit_encryption

        out["destination_transit_encryption"] = (
            capo_mediaconnect.types.flow_transit_encryption._deserialize_json(
                data["destinationTransitEncryption"]
            )
        )
    else:
        raise DeserializationError(
            "MediaConnectFlowRouterOutputConfiguration.destination_transit_encryption required"
        )
    return out
