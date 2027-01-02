"""Generated from Smithy shape ``com.amazonaws.health#AffectedAccountEntityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_health.types.account_entity

AffectedAccountEntityList: TypeAlias = list[
    "capo_health.types.account_entity.AccountEntity"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AffectedAccountEntityList:
    import capo_health.types.account_entity

    out: AffectedAccountEntityList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_health.types.account_entity._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AffectedAccountEntityList:
    import capo_health.types.account_entity

    out: AffectedAccountEntityList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_health.types.account_entity._deserialize_cbor(item))
    return out
