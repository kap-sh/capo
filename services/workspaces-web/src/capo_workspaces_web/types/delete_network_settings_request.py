"""Generated from Smithy shape ``com.amazonaws.workspacesweb#DeleteNetworkSettingsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces_web.types.arn


class DeleteNetworkSettingsRequest(TypedDict, closed=True):
    network_settings_arn: "capo_workspaces_web.types.arn.ARN"
    """<p>The ARN of the network settings.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteNetworkSettingsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteNetworkSettingsRequest:
    out: DeleteNetworkSettingsRequest = {}  # type: ignore[typeddict-item]
    if data.get("networkSettingsArn") is not None:
        out["network_settings_arn"] = data["networkSettingsArn"]
    else:
        out["network_settings_arn"] = ""
    return out
