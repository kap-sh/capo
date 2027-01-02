"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#OrganizationalUnitInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer_automation.types.organizational_unit_info

OrganizationalUnitInfoList: TypeAlias = list[
    "capo_compute_optimizer_automation.types.organizational_unit_info.OrganizationalUnitInfo"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> OrganizationalUnitInfoList:
    import capo_compute_optimizer_automation.types.organizational_unit_info

    out: OrganizationalUnitInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer_automation.types.organizational_unit_info._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> OrganizationalUnitInfoList:
    import capo_compute_optimizer_automation.types.organizational_unit_info

    out: OrganizationalUnitInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer_automation.types.organizational_unit_info._deserialize_cbor(
                item
            )
        )
    return out
