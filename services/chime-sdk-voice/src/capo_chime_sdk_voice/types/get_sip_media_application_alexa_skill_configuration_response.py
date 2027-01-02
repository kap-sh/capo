"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#GetSipMediaApplicationAlexaSkillConfigurationResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.sip_media_application_alexa_skill_configuration


class GetSipMediaApplicationAlexaSkillConfigurationResponse(TypedDict, closed=True):
    sip_media_application_alexa_skill_configuration: NotRequired[
        "capo_chime_sdk_voice.types.sip_media_application_alexa_skill_configuration.SipMediaApplicationAlexaSkillConfiguration"
    ]
    """<p>Returns the Alexa Skill configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(
    data: dict,
) -> GetSipMediaApplicationAlexaSkillConfigurationResponse:
    out: GetSipMediaApplicationAlexaSkillConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("SipMediaApplicationAlexaSkillConfiguration") is not None:
        import capo_chime_sdk_voice.types.sip_media_application_alexa_skill_configuration

        out["sip_media_application_alexa_skill_configuration"] = (
            capo_chime_sdk_voice.types.sip_media_application_alexa_skill_configuration._deserialize_json(
                data["SipMediaApplicationAlexaSkillConfiguration"]
            )
        )
    return out


def _redact_sensitive(
    value: GetSipMediaApplicationAlexaSkillConfigurationResponse,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "sip_media_application_alexa_skill_configuration" in value:
        import capo_chime_sdk_voice.types.sip_media_application_alexa_skill_configuration

        out["sip_media_application_alexa_skill_configuration"] = (
            capo_chime_sdk_voice.types.sip_media_application_alexa_skill_configuration._redact_sensitive(
                value["sip_media_application_alexa_skill_configuration"]
            )
        )
    return out
