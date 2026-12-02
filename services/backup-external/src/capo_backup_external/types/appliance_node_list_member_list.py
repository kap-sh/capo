"""Generated from Smithy shape ``com.amazonaws.backupexternal#ApplianceNodeListMemberList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup_external.types.appliance_node_list_member

ApplianceNodeListMemberList: TypeAlias = list[
    "capo_backup_external.types.appliance_node_list_member.ApplianceNodeListMember"
]


# --- restJson1 ser/de ---
def serialize_json(value: ApplianceNodeListMemberList) -> list:
    import capo_backup_external.types.appliance_node_list_member

    out: list = []
    for item in value:
        out.append(
            capo_backup_external.types.appliance_node_list_member.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> ApplianceNodeListMemberList:
    import capo_backup_external.types.appliance_node_list_member

    out: ApplianceNodeListMemberList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_backup_external.types.appliance_node_list_member.deserialize_json(item)
        )
    return out
