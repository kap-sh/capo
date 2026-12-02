"""Generated from Smithy shape ``com.amazonaws.amplifygen3#StartAuthorizationFlowResponse``."""

from typing_extensions import TypedDict


class StartAuthorizationFlowResponse(TypedDict, closed=True):
    git_provider_authorization_url: "str"
    """<p>The Git provider page where you sign in and grant access.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: StartAuthorizationFlowResponse) -> dict:
    out: dict = {}
    out["GitProviderAuthorizationUrl"] = value["git_provider_authorization_url"]
    return out


def deserialize_json(data: dict) -> StartAuthorizationFlowResponse:
    out: StartAuthorizationFlowResponse = {}  # type: ignore[typeddict-item]
    if data.get("GitProviderAuthorizationUrl") is not None:
        out["git_provider_authorization_url"] = data["GitProviderAuthorizationUrl"]
    else:
        out["git_provider_authorization_url"] = ""
    return out
