"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#ExternalSystemsConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.contact_center_system_type_list
    import capo_chime_sdk_voice.types.session_border_controller_type_list


class ExternalSystemsConfiguration(TypedDict, closed=True):
    session_border_controller_types: NotRequired[
        "capo_chime_sdk_voice.types.session_border_controller_type_list.SessionBorderControllerTypeList"
    ]
    """<p>The session border controllers.</p>"""
    contact_center_system_types: NotRequired[
        "capo_chime_sdk_voice.types.contact_center_system_type_list.ContactCenterSystemTypeList"
    ]
    """<p>The contact center system.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExternalSystemsConfiguration:
    out: ExternalSystemsConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("SessionBorderControllerTypes") is not None:
        import capo_chime_sdk_voice.types.session_border_controller_type_list

        out["session_border_controller_types"] = (
            capo_chime_sdk_voice.types.session_border_controller_type_list._deserialize_json(
                data["SessionBorderControllerTypes"]
            )
        )
    if data.get("ContactCenterSystemTypes") is not None:
        import capo_chime_sdk_voice.types.contact_center_system_type_list

        out["contact_center_system_types"] = (
            capo_chime_sdk_voice.types.contact_center_system_type_list._deserialize_json(
                data["ContactCenterSystemTypes"]
            )
        )
    return out
