"""Generated from Smithy shape ``com.amazonaws.networkmanager#DryRunRouteChangeStateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.dry_run_change_state

DryRunRouteChangeStateList: TypeAlias = list[
    "capo_networkmanager.types.dry_run_change_state.DryRunChangeState"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DryRunRouteChangeStateList) -> list:
    import capo_networkmanager.types.dry_run_change_state

    out: list = []
    for item in value:
        out.append(capo_networkmanager.types.dry_run_change_state._serialize_json(item))
    return out
