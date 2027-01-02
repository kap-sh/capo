"""Generated from Smithy shape ``com.amazonaws.partnercentralmarketing#IndustryFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_marketing.types.industry

IndustryFilterList: TypeAlias = list[
    "capo_partnercentral_marketing.types.industry.Industry"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: IndustryFilterList) -> list:
    import capo_partnercentral_marketing.types.industry

    out: list = []
    for item in value:
        out.append(capo_partnercentral_marketing.types.industry._serialize_cbor(item))
    return out
