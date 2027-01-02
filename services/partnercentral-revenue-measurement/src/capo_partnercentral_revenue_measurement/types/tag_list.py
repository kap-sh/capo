"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#TagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_revenue_measurement.types.tag

TagList: TypeAlias = list["capo_partnercentral_revenue_measurement.types.tag.Tag"]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TagList) -> list:
    import capo_partnercentral_revenue_measurement.types.tag

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_revenue_measurement.types.tag._serialize_cbor(item)
        )
    return out


def _deserialize_cbor(data: list) -> TagList:
    import capo_partnercentral_revenue_measurement.types.tag

    out: TagList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_revenue_measurement.types.tag._deserialize_cbor(item)
        )
    return out
