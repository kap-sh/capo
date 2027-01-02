"""Generated from Smithy shape ``com.amazonaws.cloudwatch#DeleteAlarmMuteRuleInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch.types.name


class DeleteAlarmMuteRuleInput(TypedDict, closed=True):
    alarm_mute_rule_name: NotRequired["capo_cloudwatch.types.name.Name"]
    """<p>The name of the alarm mute rule to delete.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DeleteAlarmMuteRuleInput) -> dict:
    out: dict = {}
    if "alarm_mute_rule_name" in value:
        out["AlarmMuteRuleName"] = value["alarm_mute_rule_name"]
    return out


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteAlarmMuteRuleInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "alarm_mute_rule_name" in value:
        pairs.append(
            (f"{key_prefix}AlarmMuteRuleName", str(value["alarm_mute_rule_name"]))
        )


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteAlarmMuteRuleInput) -> dict:
    out: dict = {}
    if "alarm_mute_rule_name" in value:
        out["AlarmMuteRuleName"] = value["alarm_mute_rule_name"]
    return out
