"""Generated from Smithy shape ``com.amazonaws.devopsguru#AccountHealths``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_guru.types.account_health

AccountHealths: TypeAlias = list["capo_devops_guru.types.account_health.AccountHealth"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AccountHealths:
    import capo_devops_guru.types.account_health

    out: AccountHealths = []
    for item in data:
        if item is None:
            continue
        out.append(capo_devops_guru.types.account_health._deserialize_json(item))
    return out
