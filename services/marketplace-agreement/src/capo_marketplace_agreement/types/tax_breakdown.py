"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#TaxBreakdown``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.tax_breakdown_item

TaxBreakdown: TypeAlias = list[
    "capo_marketplace_agreement.types.tax_breakdown_item.TaxBreakdownItem"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> TaxBreakdown:
    import capo_marketplace_agreement.types.tax_breakdown_item

    out: TaxBreakdown = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.tax_breakdown_item._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> TaxBreakdown:
    import capo_marketplace_agreement.types.tax_breakdown_item

    out: TaxBreakdown = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.tax_breakdown_item._deserialize_cbor(item)
        )
    return out
