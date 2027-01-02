"""Generated from Smithy shape ``com.amazonaws.amplifybackend#GetBackendResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifybackend.types.__string
    import capo_amplifybackend.types.list_of__string


class GetBackendResponse(TypedDict, closed=True):
    amplify_feature_flags: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>A stringified version of the cli.json file for your Amplify project.</p>"""
    amplify_meta_config: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>A stringified version of the current configs for your Amplify project.</p>"""
    app_id: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>The app ID.</p>"""
    app_name: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>The name of the app.</p>"""
    backend_environment_list: NotRequired[
        "capo_amplifybackend.types.list_of__string.ListOf__string"
    ]
    """<p>A list of backend environments in an array.</p>"""
    backend_environment_name: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>The name of the backend environment.</p>"""
    error: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>If the request failed, this is the returned error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetBackendResponse:
    out: GetBackendResponse = {}  # type: ignore[typeddict-item]
    if data.get("amplifyFeatureFlags") is not None:
        out["amplify_feature_flags"] = data["amplifyFeatureFlags"]
    if data.get("amplifyMetaConfig") is not None:
        out["amplify_meta_config"] = data["amplifyMetaConfig"]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    if data.get("appName") is not None:
        out["app_name"] = data["appName"]
    if data.get("backendEnvironmentList") is not None:
        import capo_amplifybackend.types.list_of__string

        out["backend_environment_list"] = (
            capo_amplifybackend.types.list_of__string._deserialize_json(
                data["backendEnvironmentList"]
            )
        )
    if data.get("backendEnvironmentName") is not None:
        out["backend_environment_name"] = data["backendEnvironmentName"]
    if data.get("error") is not None:
        out["error"] = data["error"]
    return out
