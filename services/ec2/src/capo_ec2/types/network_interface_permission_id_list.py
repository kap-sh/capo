"""Generated from Smithy shape ``com.amazonaws.ec2#NetworkInterfacePermissionIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.network_interface_permission_id

NetworkInterfacePermissionIdList: TypeAlias = list[
    "capo_ec2.types.network_interface_permission_id.NetworkInterfacePermissionId"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: NetworkInterfacePermissionIdList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
