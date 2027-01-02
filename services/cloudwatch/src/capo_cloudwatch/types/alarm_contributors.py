"""Generated from Smithy shape ``com.amazonaws.cloudwatch#AlarmContributors``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudwatch._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudwatch.types.alarm_contributor

AlarmContributors: TypeAlias = list[
    "capo_cloudwatch.types.alarm_contributor.AlarmContributor"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> AlarmContributors:
    import capo_cloudwatch.types.alarm_contributor

    out: AlarmContributors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch.types.alarm_contributor._deserialize_aws_json_1_0(item)
        )
    return out


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> AlarmContributors:
    import capo_cloudwatch.types.alarm_contributor

    out: AlarmContributors = []
    for child in el.findall("member"):
        out.append(capo_cloudwatch.types.alarm_contributor._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> AlarmContributors:
    import capo_cloudwatch.types.alarm_contributor

    out: AlarmContributors = []
    for child in parent.findall(tag):
        out.append(capo_cloudwatch.types.alarm_contributor._deserialize_query(child))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AlarmContributors:
    import capo_cloudwatch.types.alarm_contributor

    out: AlarmContributors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatch.types.alarm_contributor._deserialize_cbor(item))
    return out
