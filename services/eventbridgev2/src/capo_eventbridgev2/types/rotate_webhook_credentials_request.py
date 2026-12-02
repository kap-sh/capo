"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#RotateWebhookCredentialsRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eventbridgev2.types.client_token
    import capo_eventbridgev2.types.webhook_credential
    import capo_eventbridgev2.types.webhook_event_source_arn


class RotateWebhookCredentialsRequest(TypedDict, closed=True):
    event_source_arn: (
        "capo_eventbridgev2.types.webhook_event_source_arn.WebhookEventSourceArn"
    )
    """<p>The ARN of the webhook EventSource.</p>"""
    credential: NotRequired[
        "capo_eventbridgev2.types.webhook_credential.WebhookCredential"
    ]
    """<p>The new credential. Set the member that matches the authentication type of the EventSource. If you set a member that does not match the authentication type, EventBridge returns InvalidInputException. If you omit Credential, EventBridge generates a value.</p>"""
    client_token: NotRequired["capo_eventbridgev2.types.client_token.ClientToken"]
    """<p>Unique, case-sensitive identifier that ensures the idempotency of the request. The SDK generates one automatically when the field is omitted.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: RotateWebhookCredentialsRequest) -> dict:
    out: dict = {}
    out["EventSourceArn"] = value["event_source_arn"]
    if "credential" in value:
        import capo_eventbridgev2.types.webhook_credential

        out["Credential"] = capo_eventbridgev2.types.webhook_credential.serialize_cbor(
            value["credential"]
        )
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    return out


def deserialize_cbor(data: dict) -> RotateWebhookCredentialsRequest:
    out: RotateWebhookCredentialsRequest = {}  # type: ignore[typeddict-item]
    if data.get("EventSourceArn") is not None:
        out["event_source_arn"] = data["EventSourceArn"]
    else:
        out["event_source_arn"] = ""
    if data.get("Credential") is not None:
        import capo_eventbridgev2.types.webhook_credential

        out["credential"] = (
            capo_eventbridgev2.types.webhook_credential.deserialize_cbor(
                data["Credential"]
            )
        )
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    return out


def redact_sensitive(value: RotateWebhookCredentialsRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "credential" in value:
        import capo_eventbridgev2.types.webhook_credential

        out["credential"] = (
            capo_eventbridgev2.types.webhook_credential.redact_sensitive(
                value["credential"]
            )
        )
    return out
