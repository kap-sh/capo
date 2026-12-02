"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#OrganizationalUnitInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer_automation.types.organizational_unit_info

OrganizationalUnitInfoList: TypeAlias = list[
    "capo_compute_optimizer_automation.types.organizational_unit_info.OrganizationalUnitInfo"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: OrganizationalUnitInfoList) -> list:
    import capo_compute_optimizer_automation.types.organizational_unit_info

    out: list = []
    for item in value:
        out.append(
            capo_compute_optimizer_automation.types.organizational_unit_info.serialize_aws_json_1_0(
                item
            )
        )
    return out


def deserialize_aws_json_1_0(data: list) -> OrganizationalUnitInfoList:
    import capo_compute_optimizer_automation.types.organizational_unit_info

    out: OrganizationalUnitInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer_automation.types.organizational_unit_info.deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: OrganizationalUnitInfoList) -> list:
    import capo_compute_optimizer_automation.types.organizational_unit_info

    out: list = []
    for item in value:
        out.append(
            capo_compute_optimizer_automation.types.organizational_unit_info.serialize_cbor(
                item
            )
        )
    return out


def deserialize_cbor(data: list) -> OrganizationalUnitInfoList:
    import capo_compute_optimizer_automation.types.organizational_unit_info

    out: OrganizationalUnitInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer_automation.types.organizational_unit_info.deserialize_cbor(
                item
            )
        )
    return out
