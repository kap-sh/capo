"""Generated from Smithy shape ``com.amazonaws.cloudwatch#AlarmMuteRuleStatuses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch.types.alarm_mute_rule_status

AlarmMuteRuleStatuses: TypeAlias = list[
    "capo_cloudwatch.types.alarm_mute_rule_status.AlarmMuteRuleStatus"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AlarmMuteRuleStatuses) -> list:
    import capo_cloudwatch.types.alarm_mute_rule_status

    out: list = []
    for item in value:
        out.append(
            capo_cloudwatch.types.alarm_mute_rule_status._serialize_aws_json_1_0(item)
        )
    return out


# --- awsQuery ser/de ---
def _serialize_query(
    value: AlarmMuteRuleStatuses, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_cloudwatch.types.alarm_mute_rule_status

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_cloudwatch.types.alarm_mute_rule_status._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: AlarmMuteRuleStatuses, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_cloudwatch.types.alarm_mute_rule_status

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_cloudwatch.types.alarm_mute_rule_status._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AlarmMuteRuleStatuses) -> list:
    import capo_cloudwatch.types.alarm_mute_rule_status

    out: list = []
    for item in value:
        out.append(capo_cloudwatch.types.alarm_mute_rule_status._serialize_cbor(item))
    return out
