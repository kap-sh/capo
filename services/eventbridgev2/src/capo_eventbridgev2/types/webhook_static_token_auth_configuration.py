"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#WebhookStaticTokenAuthConfiguration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eventbridgev2.types.webhook_header_name
    import capo_eventbridgev2.types.webhook_secret_value


class WebhookStaticTokenAuthConfiguration(TypedDict, closed=True):
    token_http_header: "capo_eventbridgev2.types.webhook_header_name.WebhookHeaderName"
    """<p>The name of the header that carries the secret, for example X-Webhook-Secret. Reserved names are rejected: the names EventBridge's edge writes, such as Host and the X-Forwarded-* family, and the hop-by-hop and framing names an HTTP intermediary may rewrite, such as Connection and Content-Length. Authorization is allowed.</p>"""
    secret_value: NotRequired[
        "capo_eventbridgev2.types.webhook_secret_value.WebhookSecretValue"
    ]
    """<p>The token the provider sends in the header. If you omit it, EventBridge generates one. EventBridge stores the token only in AWS Secrets Manager and never returns it, including from DescribeEventSource. EventBridge compares it against the entire header value, so a provider that sends Authorization: Bearer &lt;token&gt; needs SecretValue to include the "Bearer " prefix.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: WebhookStaticTokenAuthConfiguration) -> dict:
    out: dict = {}
    out["TokenHttpHeader"] = value["token_http_header"]
    if "secret_value" in value:
        out["SecretValue"] = value["secret_value"]
    return out


def _deserialize_cbor(data: dict) -> WebhookStaticTokenAuthConfiguration:
    out: WebhookStaticTokenAuthConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("TokenHttpHeader") is not None:
        out["token_http_header"] = data["TokenHttpHeader"]
    else:
        out["token_http_header"] = ""
    if data.get("SecretValue") is not None:
        out["secret_value"] = data["SecretValue"]
    return out


def _redact_sensitive(value: WebhookStaticTokenAuthConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "secret_value" in value:
        out["secret_value"] = "*** Sensitive Data Redacted ***"
    return out
