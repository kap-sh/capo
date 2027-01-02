"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#AuthorizationData``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore_control.errors import (
    DeserializationError,
)
from capo_bedrock_agentcore_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.o_auth2_authorization_data


class AuthorizationDataOauth2Member(TypedDict, closed=True):
    oauth2: "capo_bedrock_agentcore_control.types.o_auth2_authorization_data.OAuth2AuthorizationData"


AuthorizationData: TypeAlias = AuthorizationDataOauth2Member | UnknownUnionMember


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AuthorizationData:
    if data.get("oauth2") is not None:
        import capo_bedrock_agentcore_control.types.o_auth2_authorization_data

        return {
            "oauth2": capo_bedrock_agentcore_control.types.o_auth2_authorization_data._deserialize_json(
                data["oauth2"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("AuthorizationData: no recognized variant key")
