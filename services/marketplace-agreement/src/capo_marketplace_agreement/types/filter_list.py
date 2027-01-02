"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#FilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.filter

FilterList: TypeAlias = list["capo_marketplace_agreement.types.filter.Filter"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: FilterList) -> list:
    import capo_marketplace_agreement.types.filter

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_agreement.types.filter._serialize_aws_json_1_0(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: FilterList) -> list:
    import capo_marketplace_agreement.types.filter

    out: list = []
    for item in value:
        out.append(capo_marketplace_agreement.types.filter._serialize_cbor(item))
    return out
