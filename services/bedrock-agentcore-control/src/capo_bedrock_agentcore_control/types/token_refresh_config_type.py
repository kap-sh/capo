"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#TokenRefreshConfigType``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.refresh_before_expiry_seconds


class TokenRefreshConfigType(TypedDict, closed=True):
    refresh_before_expiry_seconds: "capo_bedrock_agentcore_control.types.refresh_before_expiry_seconds.RefreshBeforeExpirySeconds"
    """<p>The number of seconds before the access token expires at which AgentCore Identity attempts to obtain a new access token. When the remaining lifetime of a stored access token is at or below this value, AgentCore Identity no longer returns the stored access token from the token vault. Instead, AgentCore Identity will attempt to obtain a new access token. Valid values are 0 to 3600.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: TokenRefreshConfigType) -> dict:
    out: dict = {}
    out["refreshBeforeExpirySeconds"] = value["refresh_before_expiry_seconds"]
    return out


def deserialize_json(data: dict) -> TokenRefreshConfigType:
    out: TokenRefreshConfigType = {}  # type: ignore[typeddict-item]
    if data.get("refreshBeforeExpirySeconds") is not None:
        out["refresh_before_expiry_seconds"] = data["refreshBeforeExpirySeconds"]
    else:
        out["refresh_before_expiry_seconds"] = 0
    return out
