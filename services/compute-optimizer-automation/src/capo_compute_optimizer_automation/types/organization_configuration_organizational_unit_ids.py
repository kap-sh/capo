"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#OrganizationConfigurationOrganizationalUnitIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer_automation.types.organizational_unit_id

OrganizationConfigurationOrganizationalUnitIds: TypeAlias = list[
    "capo_compute_optimizer_automation.types.organizational_unit_id.OrganizationalUnitId"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(
    value: OrganizationConfigurationOrganizationalUnitIds,
) -> list:
    return list(value)


def _deserialize_aws_json_1_0(
    data: list,
) -> OrganizationConfigurationOrganizationalUnitIds:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: OrganizationConfigurationOrganizationalUnitIds) -> list:
    return list(value)


def _deserialize_cbor(data: list) -> OrganizationConfigurationOrganizationalUnitIds:
    return [item for item in data if item is not None]
