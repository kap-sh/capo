"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GetIdentityProviderConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.app_name


class GetIdentityProviderConfigRequest(TypedDict, closed=True):
    app_name: "capo_amplifygen3.types.app_name.AppName"
    """<p>The name of the app.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetIdentityProviderConfigRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetIdentityProviderConfigRequest:
    out: GetIdentityProviderConfigRequest = {}  # type: ignore[typeddict-item]
    if data.get("AppName") is not None:
        out["app_name"] = data["AppName"]
    else:
        out["app_name"] = ""
    return out
