"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#WebhookAuthConfiguration``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_eventbridgev2.errors import DeserializationError, SerializationError
from capo_eventbridgev2.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_eventbridgev2.types.webhook_basic_http_auth_configuration
    import capo_eventbridgev2.types.webhook_hmac_auth_configuration
    import capo_eventbridgev2.types.webhook_static_token_auth_configuration


class WebhookAuthConfigurationStaticTokenAuthConfigurationMember(
    TypedDict, closed=True
):
    StaticTokenAuthConfiguration: "capo_eventbridgev2.types.webhook_static_token_auth_configuration.WebhookStaticTokenAuthConfiguration"


class WebhookAuthConfigurationBasicHttpAuthConfigurationMember(TypedDict, closed=True):
    BasicHttpAuthConfiguration: "capo_eventbridgev2.types.webhook_basic_http_auth_configuration.WebhookBasicHttpAuthConfiguration"


class WebhookAuthConfigurationHmacAuthConfigurationMember(TypedDict, closed=True):
    HmacAuthConfiguration: "capo_eventbridgev2.types.webhook_hmac_auth_configuration.WebhookHmacAuthConfiguration"


WebhookAuthConfiguration: TypeAlias = (
    WebhookAuthConfigurationStaticTokenAuthConfigurationMember
    | WebhookAuthConfigurationBasicHttpAuthConfigurationMember
    | WebhookAuthConfigurationHmacAuthConfigurationMember
    | UnknownUnionMember
)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: WebhookAuthConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"WebhookAuthConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "StaticTokenAuthConfiguration" in value:
        import capo_eventbridgev2.types.webhook_static_token_auth_configuration

        return {
            "StaticTokenAuthConfiguration": capo_eventbridgev2.types.webhook_static_token_auth_configuration._serialize_cbor(
                value["StaticTokenAuthConfiguration"]
            )
        }
    elif "BasicHttpAuthConfiguration" in value:
        import capo_eventbridgev2.types.webhook_basic_http_auth_configuration

        return {
            "BasicHttpAuthConfiguration": capo_eventbridgev2.types.webhook_basic_http_auth_configuration._serialize_cbor(
                value["BasicHttpAuthConfiguration"]
            )
        }
    elif "HmacAuthConfiguration" in value:
        import capo_eventbridgev2.types.webhook_hmac_auth_configuration

        return {
            "HmacAuthConfiguration": capo_eventbridgev2.types.webhook_hmac_auth_configuration._serialize_cbor(
                value["HmacAuthConfiguration"]
            )
        }
    else:
        raise SerializationError("WebhookAuthConfiguration: no variant present")


def _deserialize_cbor(data: dict) -> WebhookAuthConfiguration:
    if data.get("StaticTokenAuthConfiguration") is not None:
        import capo_eventbridgev2.types.webhook_static_token_auth_configuration

        return {
            "StaticTokenAuthConfiguration": capo_eventbridgev2.types.webhook_static_token_auth_configuration._deserialize_cbor(
                data["StaticTokenAuthConfiguration"]
            )
        }
    elif data.get("BasicHttpAuthConfiguration") is not None:
        import capo_eventbridgev2.types.webhook_basic_http_auth_configuration

        return {
            "BasicHttpAuthConfiguration": capo_eventbridgev2.types.webhook_basic_http_auth_configuration._deserialize_cbor(
                data["BasicHttpAuthConfiguration"]
            )
        }
    elif data.get("HmacAuthConfiguration") is not None:
        import capo_eventbridgev2.types.webhook_hmac_auth_configuration

        return {
            "HmacAuthConfiguration": capo_eventbridgev2.types.webhook_hmac_auth_configuration._deserialize_cbor(
                data["HmacAuthConfiguration"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "WebhookAuthConfiguration: no recognized variant key"
        )


def _redact_sensitive(value: WebhookAuthConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "StaticTokenAuthConfiguration" in value:
        import capo_eventbridgev2.types.webhook_static_token_auth_configuration

        out["StaticTokenAuthConfiguration"] = (
            capo_eventbridgev2.types.webhook_static_token_auth_configuration._redact_sensitive(
                value["StaticTokenAuthConfiguration"]
            )
        )
    if "BasicHttpAuthConfiguration" in value:
        import capo_eventbridgev2.types.webhook_basic_http_auth_configuration

        out["BasicHttpAuthConfiguration"] = (
            capo_eventbridgev2.types.webhook_basic_http_auth_configuration._redact_sensitive(
                value["BasicHttpAuthConfiguration"]
            )
        )
    if "HmacAuthConfiguration" in value:
        import capo_eventbridgev2.types.webhook_hmac_auth_configuration

        out["HmacAuthConfiguration"] = (
            capo_eventbridgev2.types.webhook_hmac_auth_configuration._redact_sensitive(
                value["HmacAuthConfiguration"]
            )
        )
    return out
