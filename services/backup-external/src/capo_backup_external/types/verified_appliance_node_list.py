"""Generated from Smithy shape ``com.amazonaws.backupexternal#VerifiedApplianceNodeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup_external.types.verified_appliance_node_list_member

VerifiedApplianceNodeList: TypeAlias = list[
    "capo_backup_external.types.verified_appliance_node_list_member.VerifiedApplianceNodeListMember"
]


# --- restJson1 ser/de ---
def serialize_json(value: VerifiedApplianceNodeList) -> list:
    import capo_backup_external.types.verified_appliance_node_list_member

    out: list = []
    for item in value:
        out.append(
            capo_backup_external.types.verified_appliance_node_list_member.serialize_json(
                item
            )
        )
    return out


def deserialize_json(data: list) -> VerifiedApplianceNodeList:
    import capo_backup_external.types.verified_appliance_node_list_member

    out: VerifiedApplianceNodeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_backup_external.types.verified_appliance_node_list_member.deserialize_json(
                item
            )
        )
    return out
