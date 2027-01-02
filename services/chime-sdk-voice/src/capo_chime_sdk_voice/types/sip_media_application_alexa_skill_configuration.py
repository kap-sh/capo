"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#SipMediaApplicationAlexaSkillConfiguration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.alexa_skill_id_list
    import capo_chime_sdk_voice.types.alexa_skill_status


class SipMediaApplicationAlexaSkillConfiguration(TypedDict, closed=True):
    alexa_skill_status: "capo_chime_sdk_voice.types.alexa_skill_status.AlexaSkillStatus"
    """<p>The status of the Alexa Skill configuration.</p>"""
    alexa_skill_ids: "capo_chime_sdk_voice.types.alexa_skill_id_list.AlexaSkillIdList"
    """<p>The ID of the Alexa Skill configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SipMediaApplicationAlexaSkillConfiguration) -> dict:
    out: dict = {}
    import capo_chime_sdk_voice.types.alexa_skill_status

    out["AlexaSkillStatus"] = (
        capo_chime_sdk_voice.types.alexa_skill_status._serialize_json(
            value["alexa_skill_status"]
        )
    )
    import capo_chime_sdk_voice.types.alexa_skill_id_list

    out["AlexaSkillIds"] = (
        capo_chime_sdk_voice.types.alexa_skill_id_list._serialize_json(
            value["alexa_skill_ids"]
        )
    )
    return out


def _deserialize_json(data: dict) -> SipMediaApplicationAlexaSkillConfiguration:
    out: SipMediaApplicationAlexaSkillConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("AlexaSkillStatus") is not None:
        import capo_chime_sdk_voice.types.alexa_skill_status

        out["alexa_skill_status"] = (
            capo_chime_sdk_voice.types.alexa_skill_status._deserialize_json(
                data["AlexaSkillStatus"]
            )
        )
    else:
        import typing

        out["alexa_skill_status"] = typing.cast(
            "capo_chime_sdk_voice.types.alexa_skill_status.AlexaSkillStatus", ""
        )
    if data.get("AlexaSkillIds") is not None:
        import capo_chime_sdk_voice.types.alexa_skill_id_list

        out["alexa_skill_ids"] = (
            capo_chime_sdk_voice.types.alexa_skill_id_list._deserialize_json(
                data["AlexaSkillIds"]
            )
        )
    else:
        out["alexa_skill_ids"] = []
    return out


def _redact_sensitive(
    value: SipMediaApplicationAlexaSkillConfiguration,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "alexa_skill_ids" in value:
        import capo_chime_sdk_voice.types.alexa_skill_id_list

        out["alexa_skill_ids"] = (
            capo_chime_sdk_voice.types.alexa_skill_id_list._redact_sensitive(
                value["alexa_skill_ids"]
            )
        )
    return out
