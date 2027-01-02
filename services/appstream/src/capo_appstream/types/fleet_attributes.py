"""Generated from Smithy shape ``com.amazonaws.appstream#FleetAttributes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appstream.types.fleet_attribute

FleetAttributes: TypeAlias = list["capo_appstream.types.fleet_attribute.FleetAttribute"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FleetAttributes) -> list:
    import capo_appstream.types.fleet_attribute

    out: list = []
    for item in value:
        out.append(capo_appstream.types.fleet_attribute._serialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: FleetAttributes) -> list:
    import capo_appstream.types.fleet_attribute

    out: list = []
    for item in value:
        out.append(capo_appstream.types.fleet_attribute._serialize_cbor(item))
    return out
