"""Generated from Smithy shape ``com.amazonaws.licensemanagerlinuxsubscriptions#InstanceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager_linux_subscriptions.types.instance

InstanceList: TypeAlias = list[
    "capo_license_manager_linux_subscriptions.types.instance.Instance"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InstanceList:
    import capo_license_manager_linux_subscriptions.types.instance

    out: InstanceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_license_manager_linux_subscriptions.types.instance._deserialize_json(
                item
            )
        )
    return out
