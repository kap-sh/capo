"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#WebhookDetails``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eventbridgev2.types.webhook_secret_arn
    import capo_eventbridgev2.types.webhook_url


class WebhookDetails(TypedDict, closed=True):
    webhook_url: NotRequired["capo_eventbridgev2.types.webhook_url.WebhookUrl"]
    """<p>The HTTPS URL to configure in the provider. The URL doesn't change for the life of the EventSource.</p>"""
    secret_arn: NotRequired[
        "capo_eventbridgev2.types.webhook_secret_arn.WebhookSecretArn"
    ]
    """<p>The ARN of the AWS Secrets Manager secret, in your account, that holds the secret.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: WebhookDetails) -> dict:
    out: dict = {}
    if "webhook_url" in value:
        out["WebhookUrl"] = value["webhook_url"]
    if "secret_arn" in value:
        out["SecretArn"] = value["secret_arn"]
    return out


def deserialize_cbor(data: dict) -> WebhookDetails:
    out: WebhookDetails = {}  # type: ignore[typeddict-item]
    if data.get("WebhookUrl") is not None:
        out["webhook_url"] = data["WebhookUrl"]
    if data.get("SecretArn") is not None:
        out["secret_arn"] = data["SecretArn"]
    return out


def redact_sensitive(value: WebhookDetails) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "webhook_url" in value:
        out["webhook_url"] = "*** Sensitive Data Redacted ***"
    return out
