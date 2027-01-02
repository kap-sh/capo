"""Generated from Smithy shape ``com.amazonaws.health#AccountEntityAggregatesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_health.types.account_entity_aggregate

AccountEntityAggregatesList: TypeAlias = list[
    "capo_health.types.account_entity_aggregate.AccountEntityAggregate"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AccountEntityAggregatesList:
    import capo_health.types.account_entity_aggregate

    out: AccountEntityAggregatesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_health.types.account_entity_aggregate._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AccountEntityAggregatesList:
    import capo_health.types.account_entity_aggregate

    out: AccountEntityAggregatesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_health.types.account_entity_aggregate._deserialize_cbor(item))
    return out
