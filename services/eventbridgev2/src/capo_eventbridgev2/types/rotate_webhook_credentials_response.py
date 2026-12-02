"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#RotateWebhookCredentialsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_eventbridgev2.types.webhook_secret_arn


class RotateWebhookCredentialsResponse(TypedDict, closed=True):
    secret_arn: "capo_eventbridgev2.types.webhook_secret_arn.WebhookSecretArn"
    """<p>The ARN of the AWS Secrets Manager secret that holds the credential. It doesn't change when the credential is rotated.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: RotateWebhookCredentialsResponse) -> dict:
    out: dict = {}
    out["SecretArn"] = value["secret_arn"]
    return out


def deserialize_cbor(data: dict) -> RotateWebhookCredentialsResponse:
    out: RotateWebhookCredentialsResponse = {}  # type: ignore[typeddict-item]
    if data.get("SecretArn") is not None:
        out["secret_arn"] = data["SecretArn"]
    else:
        out["secret_arn"] = ""
    return out
