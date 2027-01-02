"""Generated from Smithy shape ``com.amazonaws.qbusiness#AssociatedUsers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qbusiness.types.associated_user

AssociatedUsers: TypeAlias = list["capo_qbusiness.types.associated_user.AssociatedUser"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssociatedUsers:
    import capo_qbusiness.types.associated_user

    out: AssociatedUsers = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qbusiness.types.associated_user._deserialize_json(item))
    return out
