"""Generated from Smithy shape ``com.amazonaws.pinpoint#UpdateApplicationSettingsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.write_application_settings_request


class UpdateApplicationSettingsRequest(TypedDict, closed=True):
    application_id: "capo_pinpoint.types.__string.__string"
    """<p>The unique identifier for the application. This identifier is displayed as the <b>Project ID</b> on the Amazon Pinpoint console.</p>"""
    write_application_settings_request: NotRequired[
        "capo_pinpoint.types.write_application_settings_request.WriteApplicationSettingsRequest"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateApplicationSettingsRequest) -> dict:
    out: dict = {}
    if "write_application_settings_request" in value:
        import capo_pinpoint.types.write_application_settings_request

        out["WriteApplicationSettingsRequest"] = (
            capo_pinpoint.types.write_application_settings_request._serialize_json(
                value["write_application_settings_request"]
            )
        )
    return out
