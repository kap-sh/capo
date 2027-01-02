"""Generated from Smithy shape ``com.amazonaws.health#DescribeEventDetailsSuccessfulSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_health.types.event_details

DescribeEventDetailsSuccessfulSet: TypeAlias = list[
    "capo_health.types.event_details.EventDetails"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DescribeEventDetailsSuccessfulSet:
    import capo_health.types.event_details

    out: DescribeEventDetailsSuccessfulSet = []
    for item in data:
        if item is None:
            continue
        out.append(capo_health.types.event_details._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> DescribeEventDetailsSuccessfulSet:
    import capo_health.types.event_details

    out: DescribeEventDetailsSuccessfulSet = []
    for item in data:
        if item is None:
            continue
        out.append(capo_health.types.event_details._deserialize_cbor(item))
    return out
