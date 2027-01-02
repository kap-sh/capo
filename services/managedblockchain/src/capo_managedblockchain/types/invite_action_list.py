"""Generated from Smithy shape ``com.amazonaws.managedblockchain#InviteActionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_managedblockchain.types.invite_action

InviteActionList: TypeAlias = list[
    "capo_managedblockchain.types.invite_action.InviteAction"
]


# --- restJson1 ser/de ---
def _serialize_json(value: InviteActionList) -> list:
    import capo_managedblockchain.types.invite_action

    out: list = []
    for item in value:
        out.append(capo_managedblockchain.types.invite_action._serialize_json(item))
    return out


def _deserialize_json(data: list) -> InviteActionList:
    import capo_managedblockchain.types.invite_action

    out: InviteActionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_managedblockchain.types.invite_action._deserialize_json(item))
    return out
