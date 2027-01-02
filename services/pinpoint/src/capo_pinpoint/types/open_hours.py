"""Generated from Smithy shape ``com.amazonaws.pinpoint#OpenHours``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.map_of_list_of_open_hours_rules


class OpenHours(TypedDict, closed=True):
    email: NotRequired[
        "capo_pinpoint.types.map_of_list_of_open_hours_rules.MapOfListOfOpenHoursRules"
    ]
    """<p>Specifies the schedule settings for the email channel.</p>"""
    sms: NotRequired[
        "capo_pinpoint.types.map_of_list_of_open_hours_rules.MapOfListOfOpenHoursRules"
    ]
    """<p>Specifies the schedule settings for the SMS channel.</p>"""
    push: NotRequired[
        "capo_pinpoint.types.map_of_list_of_open_hours_rules.MapOfListOfOpenHoursRules"
    ]
    """<p>Specifies the schedule settings for the push channel.</p>"""
    voice: NotRequired[
        "capo_pinpoint.types.map_of_list_of_open_hours_rules.MapOfListOfOpenHoursRules"
    ]
    """<p>Specifies the schedule settings for the voice channel.</p>"""
    custom: NotRequired[
        "capo_pinpoint.types.map_of_list_of_open_hours_rules.MapOfListOfOpenHoursRules"
    ]
    """<p>Specifies the schedule settings for the custom channel.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: OpenHours) -> dict:
    out: dict = {}
    if "email" in value:
        import capo_pinpoint.types.map_of_list_of_open_hours_rules

        out["EMAIL"] = (
            capo_pinpoint.types.map_of_list_of_open_hours_rules._serialize_json(
                value["email"]
            )
        )
    if "sms" in value:
        import capo_pinpoint.types.map_of_list_of_open_hours_rules

        out["SMS"] = (
            capo_pinpoint.types.map_of_list_of_open_hours_rules._serialize_json(
                value["sms"]
            )
        )
    if "push" in value:
        import capo_pinpoint.types.map_of_list_of_open_hours_rules

        out["PUSH"] = (
            capo_pinpoint.types.map_of_list_of_open_hours_rules._serialize_json(
                value["push"]
            )
        )
    if "voice" in value:
        import capo_pinpoint.types.map_of_list_of_open_hours_rules

        out["VOICE"] = (
            capo_pinpoint.types.map_of_list_of_open_hours_rules._serialize_json(
                value["voice"]
            )
        )
    if "custom" in value:
        import capo_pinpoint.types.map_of_list_of_open_hours_rules

        out["CUSTOM"] = (
            capo_pinpoint.types.map_of_list_of_open_hours_rules._serialize_json(
                value["custom"]
            )
        )
    return out


def _deserialize_json(data: dict) -> OpenHours:
    out: OpenHours = {}  # type: ignore[typeddict-item]
    if data.get("EMAIL") is not None:
        import capo_pinpoint.types.map_of_list_of_open_hours_rules

        out["email"] = (
            capo_pinpoint.types.map_of_list_of_open_hours_rules._deserialize_json(
                data["EMAIL"]
            )
        )
    if data.get("SMS") is not None:
        import capo_pinpoint.types.map_of_list_of_open_hours_rules

        out["sms"] = (
            capo_pinpoint.types.map_of_list_of_open_hours_rules._deserialize_json(
                data["SMS"]
            )
        )
    if data.get("PUSH") is not None:
        import capo_pinpoint.types.map_of_list_of_open_hours_rules

        out["push"] = (
            capo_pinpoint.types.map_of_list_of_open_hours_rules._deserialize_json(
                data["PUSH"]
            )
        )
    if data.get("VOICE") is not None:
        import capo_pinpoint.types.map_of_list_of_open_hours_rules

        out["voice"] = (
            capo_pinpoint.types.map_of_list_of_open_hours_rules._deserialize_json(
                data["VOICE"]
            )
        )
    if data.get("CUSTOM") is not None:
        import capo_pinpoint.types.map_of_list_of_open_hours_rules

        out["custom"] = (
            capo_pinpoint.types.map_of_list_of_open_hours_rules._deserialize_json(
                data["CUSTOM"]
            )
        )
    return out
