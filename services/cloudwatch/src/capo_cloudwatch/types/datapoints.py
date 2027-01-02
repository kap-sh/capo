"""Generated from Smithy shape ``com.amazonaws.cloudwatch#Datapoints``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudwatch._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudwatch.types.datapoint

Datapoints: TypeAlias = list["capo_cloudwatch.types.datapoint.Datapoint"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> Datapoints:
    import capo_cloudwatch.types.datapoint

    out: Datapoints = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatch.types.datapoint._deserialize_aws_json_1_0(item))
    return out


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> Datapoints:
    import capo_cloudwatch.types.datapoint

    out: Datapoints = []
    for child in el.findall("member"):
        out.append(capo_cloudwatch.types.datapoint._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> Datapoints:
    import capo_cloudwatch.types.datapoint

    out: Datapoints = []
    for child in parent.findall(tag):
        out.append(capo_cloudwatch.types.datapoint._deserialize_query(child))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> Datapoints:
    import capo_cloudwatch.types.datapoint

    out: Datapoints = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatch.types.datapoint._deserialize_cbor(item))
    return out
