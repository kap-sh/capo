"""Generated from Smithy shape ``com.amazonaws.cloudwatch#AlarmHistoryItems``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudwatch._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudwatch.types.alarm_history_item

AlarmHistoryItems: TypeAlias = list[
    "capo_cloudwatch.types.alarm_history_item.AlarmHistoryItem"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> AlarmHistoryItems:
    import capo_cloudwatch.types.alarm_history_item

    out: AlarmHistoryItems = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch.types.alarm_history_item._deserialize_aws_json_1_0(item)
        )
    return out


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> AlarmHistoryItems:
    import capo_cloudwatch.types.alarm_history_item

    out: AlarmHistoryItems = []
    for child in el.findall("member"):
        out.append(capo_cloudwatch.types.alarm_history_item._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> AlarmHistoryItems:
    import capo_cloudwatch.types.alarm_history_item

    out: AlarmHistoryItems = []
    for child in parent.findall(tag):
        out.append(capo_cloudwatch.types.alarm_history_item._deserialize_query(child))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AlarmHistoryItems:
    import capo_cloudwatch.types.alarm_history_item

    out: AlarmHistoryItems = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatch.types.alarm_history_item._deserialize_cbor(item))
    return out
