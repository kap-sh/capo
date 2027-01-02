"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#PutSipMediaApplicationAlexaSkillConfigurationRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.non_empty_string
    import capo_chime_sdk_voice.types.sip_media_application_alexa_skill_configuration


class PutSipMediaApplicationAlexaSkillConfigurationRequest(TypedDict, closed=True):
    sip_media_application_id: (
        "capo_chime_sdk_voice.types.non_empty_string.NonEmptyString"
    )
    """<p>The SIP media application ID.</p>"""
    sip_media_application_alexa_skill_configuration: NotRequired[
        "capo_chime_sdk_voice.types.sip_media_application_alexa_skill_configuration.SipMediaApplicationAlexaSkillConfiguration"
    ]
    """<p>The Alexa Skill configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(
    value: PutSipMediaApplicationAlexaSkillConfigurationRequest,
) -> dict:
    out: dict = {}
    if "sip_media_application_alexa_skill_configuration" in value:
        import capo_chime_sdk_voice.types.sip_media_application_alexa_skill_configuration

        out["SipMediaApplicationAlexaSkillConfiguration"] = (
            capo_chime_sdk_voice.types.sip_media_application_alexa_skill_configuration._serialize_json(
                value["sip_media_application_alexa_skill_configuration"]
            )
        )
    return out


def _redact_sensitive(
    value: PutSipMediaApplicationAlexaSkillConfigurationRequest,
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
