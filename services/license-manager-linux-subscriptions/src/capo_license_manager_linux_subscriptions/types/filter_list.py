"""Generated from Smithy shape ``com.amazonaws.licensemanagerlinuxsubscriptions#FilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager_linux_subscriptions.types.filter

FilterList: TypeAlias = list[
    "capo_license_manager_linux_subscriptions.types.filter.Filter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: FilterList) -> list:
    import capo_license_manager_linux_subscriptions.types.filter

    out: list = []
    for item in value:
        out.append(
            capo_license_manager_linux_subscriptions.types.filter._serialize_json(item)
        )
    return out
