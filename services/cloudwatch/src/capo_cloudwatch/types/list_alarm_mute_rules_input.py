"""Generated from Smithy shape ``com.amazonaws.cloudwatch#ListAlarmMuteRulesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch.types.alarm_mute_rule_statuses
    import capo_cloudwatch.types.max_records
    import capo_cloudwatch.types.name
    import capo_cloudwatch.types.next_token


class ListAlarmMuteRulesInput(TypedDict, closed=True):
    alarm_name: NotRequired["capo_cloudwatch.types.name.Name"]
    """<p>Filter results to show only mute rules that target the specified alarm name.</p>"""
    statuses: NotRequired[
        "capo_cloudwatch.types.alarm_mute_rule_statuses.AlarmMuteRuleStatuses"
    ]
    """<p>Filter results to show only mute rules with the specified statuses. Valid values are <code>SCHEDULED</code>, <code>ACTIVE</code>, or <code>EXPIRED</code>.</p>"""
    max_records: NotRequired["capo_cloudwatch.types.max_records.MaxRecords"]
    """<p>The maximum number of mute rules to return in one call. The default is 50.</p>"""
    next_token: NotRequired["capo_cloudwatch.types.next_token.NextToken"]
    """<p>The token returned from a previous call to indicate where to continue retrieving results.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListAlarmMuteRulesInput) -> dict:
    out: dict = {}
    if "alarm_name" in value:
        out["AlarmName"] = value["alarm_name"]
    if "statuses" in value:
        import capo_cloudwatch.types.alarm_mute_rule_statuses

        out["Statuses"] = (
            capo_cloudwatch.types.alarm_mute_rule_statuses._serialize_aws_json_1_0(
                value["statuses"]
            )
        )
    if "max_records" in value:
        out["MaxRecords"] = value["max_records"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


# --- awsQuery ser/de ---
def _serialize_query(
    value: ListAlarmMuteRulesInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "alarm_name" in value:
        pairs.append((f"{key_prefix}AlarmName", str(value["alarm_name"])))
    if "statuses" in value:
        import capo_cloudwatch.types.alarm_mute_rule_statuses

        capo_cloudwatch.types.alarm_mute_rule_statuses._serialize_query(
            value["statuses"], pairs, f"{key_prefix}Statuses"
        )
    if "max_records" in value:
        pairs.append((f"{key_prefix}MaxRecords", str(value["max_records"])))
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListAlarmMuteRulesInput) -> dict:
    out: dict = {}
    if "alarm_name" in value:
        out["AlarmName"] = value["alarm_name"]
    if "statuses" in value:
        import capo_cloudwatch.types.alarm_mute_rule_statuses

        out["Statuses"] = (
            capo_cloudwatch.types.alarm_mute_rule_statuses._serialize_cbor(
                value["statuses"]
            )
        )
    if "max_records" in value:
        out["MaxRecords"] = value["max_records"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
