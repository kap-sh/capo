"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#TagKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_revenue_measurement.types.tag_key

TagKeyList: TypeAlias = list[
    "capo_partnercentral_revenue_measurement.types.tag_key.TagKey"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TagKeyList) -> list:
    return list(value)
