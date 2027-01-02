"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#OAuthDiscovery``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_credentialbroker_control.errors import (
    DeserializationError,
    SerializationError,
)
from capo_credentialbroker_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.authorization_server_metadata
    import capo_credentialbroker_control.types.discovery_url


class OAuthDiscoveryDiscoveryUrlMember(TypedDict, closed=True):
    discoveryUrl: "capo_credentialbroker_control.types.discovery_url.DiscoveryUrl"


class OAuthDiscoveryAuthorizationServerMetadataMember(TypedDict, closed=True):
    authorizationServerMetadata: "capo_credentialbroker_control.types.authorization_server_metadata.AuthorizationServerMetadata"


OAuthDiscovery: TypeAlias = (
    OAuthDiscoveryDiscoveryUrlMember
    | OAuthDiscoveryAuthorizationServerMetadataMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: OAuthDiscovery) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"OAuthDiscovery: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "discoveryUrl" in value:
        return {"discoveryUrl": value["discoveryUrl"]}
    elif "authorizationServerMetadata" in value:
        import capo_credentialbroker_control.types.authorization_server_metadata

        return {
            "authorizationServerMetadata": capo_credentialbroker_control.types.authorization_server_metadata._serialize_json(
                value["authorizationServerMetadata"]
            )
        }
    else:
        raise SerializationError("OAuthDiscovery: no variant present")


def _deserialize_json(data: dict) -> OAuthDiscovery:
    if data.get("discoveryUrl") is not None:
        return {"discoveryUrl": data["discoveryUrl"]}
    elif data.get("authorizationServerMetadata") is not None:
        import capo_credentialbroker_control.types.authorization_server_metadata

        return {
            "authorizationServerMetadata": capo_credentialbroker_control.types.authorization_server_metadata._deserialize_json(
                data["authorizationServerMetadata"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("OAuthDiscovery: no recognized variant key")
