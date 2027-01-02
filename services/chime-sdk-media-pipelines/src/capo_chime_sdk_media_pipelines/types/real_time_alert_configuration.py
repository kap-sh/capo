"""Generated from Smithy shape ``com.amazonaws.chimesdkmediapipelines#RealTimeAlertConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_media_pipelines.types.boolean
    import capo_chime_sdk_media_pipelines.types.real_time_alert_rule_list


class RealTimeAlertConfiguration(TypedDict, closed=True):
    disabled: "capo_chime_sdk_media_pipelines.types.boolean.Boolean"
    """<p>Turns off real-time alerts.</p>"""
    rules: NotRequired[
        "capo_chime_sdk_media_pipelines.types.real_time_alert_rule_list.RealTimeAlertRuleList"
    ]
    """<p>The rules in the alert. Rules specify the words or phrases that you want to be notified about.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RealTimeAlertConfiguration) -> dict:
    out: dict = {}
    out["Disabled"] = value.get("disabled", False)
    if "rules" in value:
        import capo_chime_sdk_media_pipelines.types.real_time_alert_rule_list

        out["Rules"] = (
            capo_chime_sdk_media_pipelines.types.real_time_alert_rule_list._serialize_json(
                value["rules"]
            )
        )
    return out


def _deserialize_json(data: dict) -> RealTimeAlertConfiguration:
    out: RealTimeAlertConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Disabled") is not None:
        out["disabled"] = data["Disabled"]
    else:
        out["disabled"] = False
    if data.get("Rules") is not None:
        import capo_chime_sdk_media_pipelines.types.real_time_alert_rule_list

        out["rules"] = (
            capo_chime_sdk_media_pipelines.types.real_time_alert_rule_list._deserialize_json(
                data["Rules"]
            )
        )
    return out
