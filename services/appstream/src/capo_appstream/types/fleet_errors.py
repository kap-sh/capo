"""Generated from Smithy shape ``com.amazonaws.appstream#FleetErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appstream.types.fleet_error

FleetErrors: TypeAlias = list["capo_appstream.types.fleet_error.FleetError"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FleetErrors:
    import capo_appstream.types.fleet_error

    out: FleetErrors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appstream.types.fleet_error._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> FleetErrors:
    import capo_appstream.types.fleet_error

    out: FleetErrors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appstream.types.fleet_error._deserialize_cbor(item))
    return out
