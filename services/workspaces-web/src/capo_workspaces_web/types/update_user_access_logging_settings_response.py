"""Generated from Smithy shape ``com.amazonaws.workspacesweb#UpdateUserAccessLoggingSettingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_workspaces_web.errors import DeserializationError

if TYPE_CHECKING:
    import capo_workspaces_web.types.user_access_logging_settings


class UpdateUserAccessLoggingSettingsResponse(TypedDict, closed=True):
    user_access_logging_settings: "capo_workspaces_web.types.user_access_logging_settings.UserAccessLoggingSettings"
    """<p>The user access logging settings.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateUserAccessLoggingSettingsResponse:
    out: UpdateUserAccessLoggingSettingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("userAccessLoggingSettings") is not None:
        import capo_workspaces_web.types.user_access_logging_settings

        out["user_access_logging_settings"] = (
            capo_workspaces_web.types.user_access_logging_settings._deserialize_json(
                data["userAccessLoggingSettings"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateUserAccessLoggingSettingsResponse.user_access_logging_settings required"
        )
    return out
