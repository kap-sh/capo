"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#AuthorizationData``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_agent_registry_control.errors import DeserializationError
from capo_agent_registry_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_agent_registry_control.types.o_auth2_authorization_data


class AuthorizationDataOauth2Member(TypedDict, closed=True):
    oauth2: "capo_agent_registry_control.types.o_auth2_authorization_data.OAuth2AuthorizationData"


AuthorizationData: TypeAlias = AuthorizationDataOauth2Member | UnknownUnionMember


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AuthorizationData:
    if data.get("oauth2") is not None:
        import capo_agent_registry_control.types.o_auth2_authorization_data

        return {
            "oauth2": capo_agent_registry_control.types.o_auth2_authorization_data._deserialize_json(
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


def _redact_sensitive(value: AuthorizationData) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "oauth2" in value:
        import capo_agent_registry_control.types.o_auth2_authorization_data

        out["oauth2"] = (
            capo_agent_registry_control.types.o_auth2_authorization_data._redact_sensitive(
                value["oauth2"]
            )
        )
    return out
