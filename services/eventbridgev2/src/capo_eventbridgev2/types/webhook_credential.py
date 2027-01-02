"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#WebhookCredential``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_eventbridgev2.errors import SerializationError
from capo_eventbridgev2.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_eventbridgev2.types.webhook_secret_value


class WebhookCredentialStaticTokenSecretValueMember(TypedDict, closed=True):
    StaticTokenSecretValue: (
        "capo_eventbridgev2.types.webhook_secret_value.WebhookSecretValue"
    )


class WebhookCredentialBasicHttpPasswordMember(TypedDict, closed=True):
    BasicHttpPassword: (
        "capo_eventbridgev2.types.webhook_secret_value.WebhookSecretValue"
    )


class WebhookCredentialHmacSecretValueMember(TypedDict, closed=True):
    HmacSecretValue: "capo_eventbridgev2.types.webhook_secret_value.WebhookSecretValue"


WebhookCredential: TypeAlias = (
    WebhookCredentialStaticTokenSecretValueMember
    | WebhookCredentialBasicHttpPasswordMember
    | WebhookCredentialHmacSecretValueMember
    | UnknownUnionMember
)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: WebhookCredential) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"WebhookCredential: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "StaticTokenSecretValue" in value:
        return {"StaticTokenSecretValue": value["StaticTokenSecretValue"]}
    elif "BasicHttpPassword" in value:
        return {"BasicHttpPassword": value["BasicHttpPassword"]}
    elif "HmacSecretValue" in value:
        return {"HmacSecretValue": value["HmacSecretValue"]}
    else:
        raise SerializationError("WebhookCredential: no variant present")


def _redact_sensitive(value: WebhookCredential) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "StaticTokenSecretValue" in value:
        out["StaticTokenSecretValue"] = "*** Sensitive Data Redacted ***"
    if "BasicHttpPassword" in value:
        out["BasicHttpPassword"] = "*** Sensitive Data Redacted ***"
    if "HmacSecretValue" in value:
        out["HmacSecretValue"] = "*** Sensitive Data Redacted ***"
    return out
