"""Generated from Smithy shape ``com.amazonaws.gamelift#LocationFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.location_filter

LocationFilterList: TypeAlias = list[
    "capo_gamelift.types.location_filter.LocationFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LocationFilterList) -> list:
    import capo_gamelift.types.location_filter

    out: list = []
    for item in value:
        out.append(capo_gamelift.types.location_filter._serialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: LocationFilterList) -> list:
    import capo_gamelift.types.location_filter

    out: list = []
    for item in value:
        out.append(capo_gamelift.types.location_filter._serialize_cbor(item))
    return out
