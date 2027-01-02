"""Generated from Smithy shape ``com.amazonaws.cloudwatch#ListAlarmMuteRulesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudwatch._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudwatch.types.alarm_mute_rule_summaries
    import capo_cloudwatch.types.next_token


class ListAlarmMuteRulesOutput(TypedDict, closed=True):
    alarm_mute_rule_summaries: NotRequired[
        "capo_cloudwatch.types.alarm_mute_rule_summaries.AlarmMuteRuleSummaries"
    ]
    """<p>A list of alarm mute rule summaries.</p>"""
    next_token: NotRequired["capo_cloudwatch.types.next_token.NextToken"]
    """<p>The token to use when requesting the next set of results. If this field is absent, there are no more results to retrieve.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListAlarmMuteRulesOutput:
    out: ListAlarmMuteRulesOutput = {}  # type: ignore[typeddict-item]
    if data.get("AlarmMuteRuleSummaries") is not None:
        import capo_cloudwatch.types.alarm_mute_rule_summaries

        out["alarm_mute_rule_summaries"] = (
            capo_cloudwatch.types.alarm_mute_rule_summaries._deserialize_aws_json_1_0(
                data["AlarmMuteRuleSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ListAlarmMuteRulesOutput:
    out: ListAlarmMuteRulesOutput = {}  # type: ignore[typeddict-item]
    child_alarm_mute_rule_summaries = el.find("AlarmMuteRuleSummaries")
    if child_alarm_mute_rule_summaries is not None:
        import capo_cloudwatch.types.alarm_mute_rule_summaries

        out["alarm_mute_rule_summaries"] = (
            capo_cloudwatch.types.alarm_mute_rule_summaries._deserialize_query(
                child_alarm_mute_rule_summaries
            )
        )
    child_next_token = el.find("NextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListAlarmMuteRulesOutput:
    out: ListAlarmMuteRulesOutput = {}  # type: ignore[typeddict-item]
    if data.get("AlarmMuteRuleSummaries") is not None:
        import capo_cloudwatch.types.alarm_mute_rule_summaries

        out["alarm_mute_rule_summaries"] = (
            capo_cloudwatch.types.alarm_mute_rule_summaries._deserialize_cbor(
                data["AlarmMuteRuleSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
