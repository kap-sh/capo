"""Generated from Smithy shape ``com.amazonaws.appintegrations#IframeConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appintegrations.types.iframe_permission_list


class IframeConfig(TypedDict, closed=True):
    allow: NotRequired[
        "capo_appintegrations.types.iframe_permission_list.IframePermissionList"
    ]
    """<p>The list of features that are allowed in the iframe.</p>"""
    sandbox: NotRequired[
        "capo_appintegrations.types.iframe_permission_list.IframePermissionList"
    ]
    """<p>The list of sandbox attributes for the iframe.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IframeConfig) -> dict:
    out: dict = {}
    if "allow" in value:
        import capo_appintegrations.types.iframe_permission_list

        out["Allow"] = (
            capo_appintegrations.types.iframe_permission_list._serialize_json(
                value["allow"]
            )
        )
    if "sandbox" in value:
        import capo_appintegrations.types.iframe_permission_list

        out["Sandbox"] = (
            capo_appintegrations.types.iframe_permission_list._serialize_json(
                value["sandbox"]
            )
        )
    return out


def _deserialize_json(data: dict) -> IframeConfig:
    out: IframeConfig = {}  # type: ignore[typeddict-item]
    if data.get("Allow") is not None:
        import capo_appintegrations.types.iframe_permission_list

        out["allow"] = (
            capo_appintegrations.types.iframe_permission_list._deserialize_json(
                data["Allow"]
            )
        )
    if data.get("Sandbox") is not None:
        import capo_appintegrations.types.iframe_permission_list

        out["sandbox"] = (
            capo_appintegrations.types.iframe_permission_list._deserialize_json(
                data["Sandbox"]
            )
        )
    return out
