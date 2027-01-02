"""Generated from Smithy shape ``com.amazonaws.assurance#RegionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.aws_region

RegionList: TypeAlias = list["capo_assurance.types.aws_region.AwsRegion"]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RegionList) -> list:
    return list(value)


def _deserialize_cbor(data: list) -> RegionList:
    return [item for item in data if item is not None]
