"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#EventSourceDetails``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eventbridgev2.types.webhook_details


class EventSourceDetails(TypedDict, closed=True):
    webhook_details: NotRequired[
        "capo_eventbridgev2.types.webhook_details.WebhookDetails"
    ]
    """<p>Values generated for a webhook EventSource.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: EventSourceDetails) -> dict:
    out: dict = {}
    if "webhook_details" in value:
        import capo_eventbridgev2.types.webhook_details

        out["WebhookDetails"] = capo_eventbridgev2.types.webhook_details.serialize_cbor(
            value["webhook_details"]
        )
    return out


def deserialize_cbor(data: dict) -> EventSourceDetails:
    out: EventSourceDetails = {}  # type: ignore[typeddict-item]
    if data.get("WebhookDetails") is not None:
        import capo_eventbridgev2.types.webhook_details

        out["webhook_details"] = (
            capo_eventbridgev2.types.webhook_details.deserialize_cbor(
                data["WebhookDetails"]
            )
        )
    return out


def redact_sensitive(value: EventSourceDetails) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "webhook_details" in value:
        import capo_eventbridgev2.types.webhook_details

        out["webhook_details"] = (
            capo_eventbridgev2.types.webhook_details.redact_sensitive(
                value["webhook_details"]
            )
        )
    return out
