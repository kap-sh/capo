"""Generated from Smithy shape ``com.amazonaws.chime#SigninDelegateGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chime.types.signin_delegate_group

SigninDelegateGroupList: TypeAlias = list[
    "capo_chime.types.signin_delegate_group.SigninDelegateGroup"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SigninDelegateGroupList) -> list:
    import capo_chime.types.signin_delegate_group

    out: list = []
    for item in value:
        out.append(capo_chime.types.signin_delegate_group._serialize_json(item))
    return out


def _deserialize_json(data: list) -> SigninDelegateGroupList:
    import capo_chime.types.signin_delegate_group

    out: SigninDelegateGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_chime.types.signin_delegate_group._deserialize_json(item))
    return out
