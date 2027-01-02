"""Generated from Smithy shape ``com.amazonaws.partnercentralmarketing#CustomerSegmentFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_marketing.types.customer_segment

CustomerSegmentFilterList: TypeAlias = list[
    "capo_partnercentral_marketing.types.customer_segment.CustomerSegment"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CustomerSegmentFilterList) -> list:
    import capo_partnercentral_marketing.types.customer_segment

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_marketing.types.customer_segment._serialize_cbor(item)
        )
    return out
