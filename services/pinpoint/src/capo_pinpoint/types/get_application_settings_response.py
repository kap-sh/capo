"""Generated from Smithy shape ``com.amazonaws.pinpoint#GetApplicationSettingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.application_settings_resource


class GetApplicationSettingsResponse(TypedDict, closed=True):
    application_settings_resource: NotRequired[
        "capo_pinpoint.types.application_settings_resource.ApplicationSettingsResource"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetApplicationSettingsResponse:
    out: GetApplicationSettingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationSettingsResource") is not None:
        import capo_pinpoint.types.application_settings_resource

        out["application_settings_resource"] = (
            capo_pinpoint.types.application_settings_resource._deserialize_json(
                data["ApplicationSettingsResource"]
            )
        )
    return out
