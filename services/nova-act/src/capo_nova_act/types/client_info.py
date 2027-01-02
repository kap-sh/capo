"""Generated from Smithy shape ``com.amazonaws.novaact#ClientInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_nova_act.types.non_blank_string


class ClientInfo(TypedDict, closed=True):
    compatibility_version: "int"
    """<p>The compatibility version of the client, used to ensure API compatibility.</p>"""
    sdk_version: NotRequired["capo_nova_act.types.non_blank_string.NonBlankString"]
    """<p>The version of the SDK being used by the client.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ClientInfo) -> dict:
    out: dict = {}
    out["compatibilityVersion"] = value["compatibility_version"]
    if "sdk_version" in value:
        out["sdkVersion"] = value["sdk_version"]
    return out
