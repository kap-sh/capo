"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#Proxy``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import DeserializationError, SerializationError
from capo_bedrock_agentcore.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.external_proxy


class ProxyExternalProxyMember(TypedDict, closed=True):
    externalProxy: "capo_bedrock_agentcore.types.external_proxy.ExternalProxy"


Proxy: TypeAlias = ProxyExternalProxyMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: Proxy) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"Proxy: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "externalProxy" in value:
        import capo_bedrock_agentcore.types.external_proxy

        return {
            "externalProxy": capo_bedrock_agentcore.types.external_proxy._serialize_json(
                value["externalProxy"]
            )
        }
    else:
        raise SerializationError("Proxy: no variant present")


def _deserialize_json(data: dict) -> Proxy:
    if data.get("externalProxy") is not None:
        import capo_bedrock_agentcore.types.external_proxy

        return {
            "externalProxy": capo_bedrock_agentcore.types.external_proxy._deserialize_json(
                data["externalProxy"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("Proxy: no recognized variant key")
