"""Generated from Smithy shape ``com.amazonaws.health#OrganizationEventDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_health.types.account_id
    import capo_health.types.event
    import capo_health.types.event_description
    import capo_health.types.event_metadata


class OrganizationEventDetails(TypedDict, closed=True):
    aws_account_id: NotRequired["capo_health.types.account_id.accountId"]
    """<p>The 12-digit Amazon Web Services account numbers that contains the affected entities.</p>"""
    event: NotRequired["capo_health.types.event.Event"]
    event_description: NotRequired[
        "capo_health.types.event_description.EventDescription"
    ]
    event_metadata: NotRequired["capo_health.types.event_metadata.eventMetadata"]
    """<p>Additional metadata about the event.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> OrganizationEventDetails:
    out: OrganizationEventDetails = {}  # type: ignore[typeddict-item]
    if data.get("awsAccountId") is not None:
        out["aws_account_id"] = data["awsAccountId"]
    if data.get("event") is not None:
        import capo_health.types.event

        out["event"] = capo_health.types.event._deserialize_aws_json_1_1(data["event"])
    if data.get("eventDescription") is not None:
        import capo_health.types.event_description

        out["event_description"] = (
            capo_health.types.event_description._deserialize_aws_json_1_1(
                data["eventDescription"]
            )
        )
    if data.get("eventMetadata") is not None:
        import capo_health.types.event_metadata

        out["event_metadata"] = (
            capo_health.types.event_metadata._deserialize_aws_json_1_1(
                data["eventMetadata"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> OrganizationEventDetails:
    out: OrganizationEventDetails = {}  # type: ignore[typeddict-item]
    if data.get("awsAccountId") is not None:
        out["aws_account_id"] = data["awsAccountId"]
    if data.get("event") is not None:
        import capo_health.types.event

        out["event"] = capo_health.types.event._deserialize_cbor(data["event"])
    if data.get("eventDescription") is not None:
        import capo_health.types.event_description

        out["event_description"] = (
            capo_health.types.event_description._deserialize_cbor(
                data["eventDescription"]
            )
        )
    if data.get("eventMetadata") is not None:
        import capo_health.types.event_metadata

        out["event_metadata"] = capo_health.types.event_metadata._deserialize_cbor(
            data["eventMetadata"]
        )
    return out
