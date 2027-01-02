"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#OrganizationalUnitIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer_automation.types.organizational_unit_id

OrganizationalUnitIds: TypeAlias = list[
    "capo_compute_optimizer_automation.types.organizational_unit_id.OrganizationalUnitId"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: OrganizationalUnitIds) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: OrganizationalUnitIds) -> list:
    return list(value)
