"""Generated from Smithy shape ``com.amazonaws.cloudwatch#DatapointValues``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudwatch._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudwatch.types.datapoint_value

DatapointValues: TypeAlias = list[
    "capo_cloudwatch.types.datapoint_value.DatapointValue"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> DatapointValues:
    return [float(item) for item in data if item is not None]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DatapointValues:
    out: DatapointValues = []
    for child in el.findall("member"):
        out.append(float(child.text or ""))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> DatapointValues:
    out: DatapointValues = []
    for child in parent.findall(tag):
        out.append(float(child.text or ""))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> DatapointValues:
    return [float(item) for item in data if item is not None]
