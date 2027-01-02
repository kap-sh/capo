"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#DimensionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.dimension

DimensionList: TypeAlias = list["capo_marketplace_agreement.types.dimension.Dimension"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DimensionList) -> list:
    import capo_marketplace_agreement.types.dimension

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_agreement.types.dimension._serialize_aws_json_1_0(item)
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> DimensionList:
    import capo_marketplace_agreement.types.dimension

    out: DimensionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.dimension._deserialize_aws_json_1_0(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DimensionList) -> list:
    import capo_marketplace_agreement.types.dimension

    out: list = []
    for item in value:
        out.append(capo_marketplace_agreement.types.dimension._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> DimensionList:
    import capo_marketplace_agreement.types.dimension

    out: DimensionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_marketplace_agreement.types.dimension._deserialize_cbor(item))
    return out
