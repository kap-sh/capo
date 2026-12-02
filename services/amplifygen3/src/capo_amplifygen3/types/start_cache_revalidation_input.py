"""Generated from Smithy shape ``com.amazonaws.amplifygen3#StartCacheRevalidationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.app_name
    import capo_amplifygen3.types.cache_tag_list
    import capo_amplifygen3.types.deployment_id
    import capo_amplifygen3.types.environment_name
    import capo_amplifygen3.types.expiration_period_seconds


class StartCacheRevalidationInput(TypedDict, closed=True):
    app_name: "capo_amplifygen3.types.app_name.AppName"
    """<p>The name of the app.</p>"""
    environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName"
    """<p>The name of the environment.</p>"""
    deployment_id: "capo_amplifygen3.types.deployment_id.DeploymentId"
    """<p>The ID of the deployment.</p>"""
    cache_tags: "capo_amplifygen3.types.cache_tag_list.CacheTagList"
    """<p>The cache tags that identify the content to revalidate.</p>"""
    expiration_period_seconds: NotRequired[
        "capo_amplifygen3.types.expiration_period_seconds.ExpirationPeriodSeconds"
    ]
    """<p>The period, in seconds, after which the revalidated content expires.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: StartCacheRevalidationInput) -> dict:
    out: dict = {}
    out["AppName"] = value["app_name"]
    out["EnvironmentName"] = value["environment_name"]
    out["DeploymentId"] = value["deployment_id"]
    import capo_amplifygen3.types.cache_tag_list

    out["CacheTags"] = capo_amplifygen3.types.cache_tag_list.serialize_json(
        value["cache_tags"]
    )
    if "expiration_period_seconds" in value:
        out["ExpirationPeriodSeconds"] = value["expiration_period_seconds"]
    return out


def deserialize_json(data: dict) -> StartCacheRevalidationInput:
    out: StartCacheRevalidationInput = {}  # type: ignore[typeddict-item]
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
    if data.get("ExpirationPeriodSeconds") is not None:
        out["expiration_period_seconds"] = data["ExpirationPeriodSeconds"]
    return out
