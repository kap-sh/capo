"""Generated from Smithy shape ``com.amazonaws.backupexternal#ApplianceListMemberList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup_external.types.appliance_list_member

ApplianceListMemberList: TypeAlias = list[
    "capo_backup_external.types.appliance_list_member.ApplianceListMember"
]


# --- restJson1 ser/de ---
def serialize_json(value: ApplianceListMemberList) -> list:
    import capo_backup_external.types.appliance_list_member

    out: list = []
    for item in value:
        out.append(
            capo_backup_external.types.appliance_list_member.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> ApplianceListMemberList:
    import capo_backup_external.types.appliance_list_member

    out: ApplianceListMemberList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_backup_external.types.appliance_list_member.deserialize_json(item)
        )
    return out
