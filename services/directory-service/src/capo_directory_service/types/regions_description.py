"""Generated from Smithy shape ``com.amazonaws.directoryservice#RegionsDescription``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_directory_service.types.region_description

RegionsDescription: TypeAlias = list[
    "capo_directory_service.types.region_description.RegionDescription"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RegionsDescription:
    import capo_directory_service.types.region_description

    out: RegionsDescription = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_directory_service.types.region_description._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RegionsDescription:
    import capo_directory_service.types.region_description

    out: RegionsDescription = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_directory_service.types.region_description._deserialize_cbor(item)
        )
    return out
