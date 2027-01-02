"""Generated from Smithy shape ``com.amazonaws.cloudwatch#DatapointValueMap``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudwatch._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudwatch.types.datapoint_value
    import capo_cloudwatch.types.extended_statistic

DatapointValueMap: TypeAlias = dict[
    "capo_cloudwatch.types.extended_statistic.ExtendedStatistic",
    "capo_cloudwatch.types.datapoint_value.DatapointValue",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DatapointValueMap:
    out: DatapointValueMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = float(value)
    return out


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DatapointValueMap:
    out: DatapointValueMap = {}
    for entry in el.findall("entry"):
        key_element = entry.find("key")
        value_element = entry.find("value")
        if key_element is None or value_element is None:
            continue
        key = str(key_element.text or "")
        value = float(str(value_element.text))
        out[key] = value
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> DatapointValueMap:
    out: DatapointValueMap = {}
    for entry in parent.findall(tag):
        key_element = entry.find("key")
        value_element = entry.find("value")
        if key_element is None or value_element is None:
            continue
        key = str(key_element.text or "")
        value = float(str(value_element.text))
        out[key] = value
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DatapointValueMap:
    out: DatapointValueMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = float(value)
    return out
