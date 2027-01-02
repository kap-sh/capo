"""Generated from Smithy shape ``com.amazonaws.gamelift#LocationConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.location_configuration

LocationConfigurationList: TypeAlias = list[
    "capo_gamelift.types.location_configuration.LocationConfiguration"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LocationConfigurationList) -> list:
    import capo_gamelift.types.location_configuration

    out: list = []
    for item in value:
        out.append(
            capo_gamelift.types.location_configuration._serialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: LocationConfigurationList) -> list:
    import capo_gamelift.types.location_configuration

    out: list = []
    for item in value:
        out.append(capo_gamelift.types.location_configuration._serialize_cbor(item))
    return out
