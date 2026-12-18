"""Generated from Smithy shape ``com.amazonaws.amplifygen3#CancelGradualRolloutRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.alias_name
    import capo_amplifygen3.types.app_name
    import capo_amplifygen3.types.environment_name


class CancelGradualRolloutRequest(TypedDict, closed=True):
    app_name: "capo_amplifygen3.types.app_name.AppName"
    """<p>The name of the app.</p>"""
    environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName"
    """<p>The name of the environment.</p>"""
    alias_name: "capo_amplifygen3.types.alias_name.AliasName"
    """<p>The name of the alias.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CancelGradualRolloutRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> CancelGradualRolloutRequest:
    out: CancelGradualRolloutRequest = {}  # type: ignore[typeddict-item]
    if data.get("AppName") is not None:
        out["app_name"] = data["AppName"]
    else:
        out["app_name"] = ""
    if data.get("EnvironmentName") is not None:
        out["environment_name"] = data["EnvironmentName"]
    else:
        out["environment_name"] = ""
    if data.get("AliasName") is not None:
        out["alias_name"] = data["AliasName"]
    else:
        out["alias_name"] = ""
    return out
