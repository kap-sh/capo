"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ResetCacheInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.app_name
    import capo_amplifygen3.types.cache_tag_list
    import capo_amplifygen3.types.deployment_id
    import capo_amplifygen3.types.environment_name


class ResetCacheInput(TypedDict, closed=True):
    app_name: "capo_amplifygen3.types.app_name.AppName"
    """<p>The name of the app.</p>"""
    environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName"
    """<p>The name of the environment.</p>"""
    deployment_id: "capo_amplifygen3.types.deployment_id.DeploymentId"
    """<p>The ID of the deployment.</p>"""
    cache_tags: "capo_amplifygen3.types.cache_tag_list.CacheTagList"
    """<p>The cache tags that identify the content to remove.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ResetCacheInput) -> dict:
    out: dict = {}
    out["AppName"] = value["app_name"]
    out["EnvironmentName"] = value["environment_name"]
    out["DeploymentId"] = value["deployment_id"]
    import capo_amplifygen3.types.cache_tag_list

    out["CacheTags"] = capo_amplifygen3.types.cache_tag_list.serialize_json(
        value["cache_tags"]
    )
    return out


def deserialize_json(data: dict) -> ResetCacheInput:
    out: ResetCacheInput = {}  # type: ignore[typeddict-item]
    if data.get("AppName") is not None:
        out["app_name"] = data["AppName"]
    else:
        out["app_name"] = ""
    if data.get("EnvironmentName") is not None:
        out["environment_name"] = data["EnvironmentName"]
    else:
        out["environment_name"] = ""
    if data.get("DeploymentId") is not None:
        out["deployment_id"] = data["DeploymentId"]
    else:
        out["deployment_id"] = ""
    if data.get("CacheTags") is not None:
        import capo_amplifygen3.types.cache_tag_list

        out["cache_tags"] = capo_amplifygen3.types.cache_tag_list.deserialize_json(
            data["CacheTags"]
        )
    else:
        out["cache_tags"] = []
    return out
