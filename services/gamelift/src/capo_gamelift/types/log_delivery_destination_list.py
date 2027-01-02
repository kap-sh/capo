"""Generated from Smithy shape ``com.amazonaws.gamelift#LogDeliveryDestinationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.log_delivery_destination

LogDeliveryDestinationList: TypeAlias = list[
    "capo_gamelift.types.log_delivery_destination.LogDeliveryDestination"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LogDeliveryDestinationList) -> list:
    import capo_gamelift.types.log_delivery_destination

    out: list = []
    for item in value:
        out.append(
            capo_gamelift.types.log_delivery_destination._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> LogDeliveryDestinationList:
    import capo_gamelift.types.log_delivery_destination

    out: LogDeliveryDestinationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_gamelift.types.log_delivery_destination._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: LogDeliveryDestinationList) -> list:
    import capo_gamelift.types.log_delivery_destination

    out: list = []
    for item in value:
        out.append(capo_gamelift.types.log_delivery_destination._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> LogDeliveryDestinationList:
    import capo_gamelift.types.log_delivery_destination

    out: LogDeliveryDestinationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_gamelift.types.log_delivery_destination._deserialize_cbor(item))
    return out
