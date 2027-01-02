"""Generated from Smithy shape ``com.amazonaws.gamelift#MetricGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.metric_group

MetricGroupList: TypeAlias = list["capo_gamelift.types.metric_group.MetricGroup"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MetricGroupList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> MetricGroupList:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: MetricGroupList) -> list:
    return list(value)


def _deserialize_cbor(data: list) -> MetricGroupList:
    return [item for item in data if item is not None]
