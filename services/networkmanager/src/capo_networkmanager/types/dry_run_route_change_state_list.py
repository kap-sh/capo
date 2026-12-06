"""Generated from Smithy shape ``com.amazonaws.networkmanager#DryRunRouteChangeStateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.dry_run_change_state

DryRunRouteChangeStateList: TypeAlias = list[
    "capo_networkmanager.types.dry_run_change_state.DryRunChangeState"
]


# --- restJson1 ser/de ---
def serialize_json(value: DryRunRouteChangeStateList) -> list:
    import capo_networkmanager.types.dry_run_change_state

    out: list = []
    for item in value:
        out.append(capo_networkmanager.types.dry_run_change_state.serialize_json(item))
    return out


def deserialize_json(data: list) -> DryRunRouteChangeStateList:
    import capo_networkmanager.types.dry_run_change_state

    out: DryRunRouteChangeStateList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_networkmanager.types.dry_run_change_state.deserialize_json(item)
        )
    return out
