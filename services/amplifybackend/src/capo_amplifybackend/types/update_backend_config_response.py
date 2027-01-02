"""Generated from Smithy shape ``com.amazonaws.amplifybackend#UpdateBackendConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifybackend.types.__string
    import capo_amplifybackend.types.login_auth_config_req_obj


class UpdateBackendConfigResponse(TypedDict, closed=True):
    app_id: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>The app ID.</p>"""
    backend_manager_app_id: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>The app ID for the backend manager.</p>"""
    error: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>If the request fails, this error is returned.</p>"""
    login_auth_config: NotRequired[
        "capo_amplifybackend.types.login_auth_config_req_obj.LoginAuthConfigReqObj"
    ]
    """<p>Describes the Amazon Cognito configurations for the Admin UI auth resource to log in with.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateBackendConfigResponse:
    out: UpdateBackendConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    if data.get("backendManagerAppId") is not None:
        out["backend_manager_app_id"] = data["backendManagerAppId"]
    if data.get("error") is not None:
        out["error"] = data["error"]
    if data.get("loginAuthConfig") is not None:
        import capo_amplifybackend.types.login_auth_config_req_obj

        out["login_auth_config"] = (
            capo_amplifybackend.types.login_auth_config_req_obj._deserialize_json(
                data["loginAuthConfig"]
            )
        )
    return out
