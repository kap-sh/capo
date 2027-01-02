"""Generated from Smithy shape ``com.amazonaws.wellarchitected#AccountSummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.check_status
    import capo_wellarchitected.types.check_status_count

AccountSummary: TypeAlias = dict[
    "capo_wellarchitected.types.check_status.CheckStatus",
    "capo_wellarchitected.types.check_status_count.CheckStatusCount",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AccountSummary:
    out: AccountSummary = {}
    for key, value in data.items():
        import capo_wellarchitected.types.check_status

        if value is None:
            continue
        out[capo_wellarchitected.types.check_status._deserialize_json(key)] = value
    return out
