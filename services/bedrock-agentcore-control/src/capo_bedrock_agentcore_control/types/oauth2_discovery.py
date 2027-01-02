"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#Oauth2Discovery``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore_control.errors import (
    DeserializationError,
    SerializationError,
)
from capo_bedrock_agentcore_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.discovery_url_type
    import capo_bedrock_agentcore_control.types.oauth2_authorization_server_metadata


class Oauth2DiscoveryDiscoveryUrlMember(TypedDict, closed=True):
    discoveryUrl: (
        "capo_bedrock_agentcore_control.types.discovery_url_type.DiscoveryUrlType"
    )


class Oauth2DiscoveryAuthorizationServerMetadataMember(TypedDict, closed=True):
    authorizationServerMetadata: "capo_bedrock_agentcore_control.types.oauth2_authorization_server_metadata.Oauth2AuthorizationServerMetadata"


Oauth2Discovery: TypeAlias = (
    Oauth2DiscoveryDiscoveryUrlMember
    | Oauth2DiscoveryAuthorizationServerMetadataMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: Oauth2Discovery) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"Oauth2Discovery: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "discoveryUrl" in value:
        return {"discoveryUrl": value["discoveryUrl"]}
    elif "authorizationServerMetadata" in value:
        import capo_bedrock_agentcore_control.types.oauth2_authorization_server_metadata

        return {
            "authorizationServerMetadata": capo_bedrock_agentcore_control.types.oauth2_authorization_server_metadata._serialize_json(
                value["authorizationServerMetadata"]
            )
        }
    else:
        raise SerializationError("Oauth2Discovery: no variant present")


def _deserialize_json(data: dict) -> Oauth2Discovery:
    if data.get("discoveryUrl") is not None:
        return {"discoveryUrl": data["discoveryUrl"]}
    elif data.get("authorizationServerMetadata") is not None:
        import capo_bedrock_agentcore_control.types.oauth2_authorization_server_metadata

        return {
            "authorizationServerMetadata": capo_bedrock_agentcore_control.types.oauth2_authorization_server_metadata._deserialize_json(
                data["authorizationServerMetadata"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("Oauth2Discovery: no recognized variant key")
