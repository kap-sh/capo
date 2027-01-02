"""Generated from Smithy shape ``com.amazonaws.cloudwatch#CompositeAlarms``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudwatch._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudwatch.types.composite_alarm

CompositeAlarms: TypeAlias = list[
    "capo_cloudwatch.types.composite_alarm.CompositeAlarm"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> CompositeAlarms:
    import capo_cloudwatch.types.composite_alarm

    out: CompositeAlarms = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch.types.composite_alarm._deserialize_aws_json_1_0(item)
        )
    return out


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CompositeAlarms:
    import capo_cloudwatch.types.composite_alarm

    out: CompositeAlarms = []
    for child in el.findall("member"):
        out.append(capo_cloudwatch.types.composite_alarm._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> CompositeAlarms:
    import capo_cloudwatch.types.composite_alarm

    out: CompositeAlarms = []
    for child in parent.findall(tag):
        out.append(capo_cloudwatch.types.composite_alarm._deserialize_query(child))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> CompositeAlarms:
    import capo_cloudwatch.types.composite_alarm

    out: CompositeAlarms = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatch.types.composite_alarm._deserialize_cbor(item))
    return out
