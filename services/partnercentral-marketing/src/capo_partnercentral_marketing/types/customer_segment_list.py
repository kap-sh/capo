"""Generated from Smithy shape ``com.amazonaws.partnercentralmarketing#CustomerSegmentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_marketing.types.customer_segment

CustomerSegmentList: TypeAlias = list[
    "capo_partnercentral_marketing.types.customer_segment.CustomerSegment"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> CustomerSegmentList:
    import capo_partnercentral_marketing.types.customer_segment

    out: CustomerSegmentList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_marketing.types.customer_segment._deserialize_cbor(item)
        )
    return out
