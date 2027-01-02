"""Generated from Smithy shape ``com.amazonaws.health#EventAggregateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_health.types.event_aggregate

EventAggregateList: TypeAlias = list["capo_health.types.event_aggregate.EventAggregate"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EventAggregateList:
    import capo_health.types.event_aggregate

    out: EventAggregateList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_health.types.event_aggregate._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> EventAggregateList:
    import capo_health.types.event_aggregate

    out: EventAggregateList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_health.types.event_aggregate._deserialize_cbor(item))
    return out
