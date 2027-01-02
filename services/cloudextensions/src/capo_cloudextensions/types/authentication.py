"""Generated from Smithy shape ``com.amazonaws.cloudextensions#Authentication``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_cloudextensions.errors import DeserializationError, SerializationError
from capo_cloudextensions.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cloudextensions.types.extension_key
    import capo_cloudextensions.types.runtime_credentials


class AuthenticationNoneMember(TypedDict, closed=True):
    none: "bool"


class AuthenticationRuntimeCredentialsMember(TypedDict, closed=True):
    runtimeCredentials: (
        "capo_cloudextensions.types.runtime_credentials.RuntimeCredentials"
    )


class AuthenticationExtensionKeyMember(TypedDict, closed=True):
    extensionKey: "capo_cloudextensions.types.extension_key.ExtensionKey"


Authentication: TypeAlias = (
    AuthenticationNoneMember
    | AuthenticationRuntimeCredentialsMember
    | AuthenticationExtensionKeyMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: Authentication) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"Authentication: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "none" in value:
        return {"none": value["none"]}
    elif "runtimeCredentials" in value:
        import capo_cloudextensions.types.runtime_credentials

        return {
            "runtimeCredentials": capo_cloudextensions.types.runtime_credentials._serialize_json(
                value["runtimeCredentials"]
            )
        }
    elif "extensionKey" in value:
        import capo_cloudextensions.types.extension_key

        return {
            "extensionKey": capo_cloudextensions.types.extension_key._serialize_json(
                value["extensionKey"]
            )
        }
    else:
        raise SerializationError("Authentication: no variant present")


def _deserialize_json(data: dict) -> Authentication:
    if data.get("none") is not None:
        return {"none": data["none"]}
    elif data.get("runtimeCredentials") is not None:
        import capo_cloudextensions.types.runtime_credentials

        return {
            "runtimeCredentials": capo_cloudextensions.types.runtime_credentials._deserialize_json(
                data["runtimeCredentials"]
            )
        }
    elif data.get("extensionKey") is not None:
        import capo_cloudextensions.types.extension_key

        return {
            "extensionKey": capo_cloudextensions.types.extension_key._deserialize_json(
                data["extensionKey"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("Authentication: no recognized variant key")


def _redact_sensitive(value: Authentication) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "extensionKey" in value:
        import capo_cloudextensions.types.extension_key

        out["extensionKey"] = (
            capo_cloudextensions.types.extension_key._redact_sensitive(
                value["extensionKey"]
            )
        )
    return out
