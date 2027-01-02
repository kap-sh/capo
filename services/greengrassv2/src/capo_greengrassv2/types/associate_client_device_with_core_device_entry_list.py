"""Generated from Smithy shape ``com.amazonaws.greengrassv2#AssociateClientDeviceWithCoreDeviceEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_greengrassv2.types.associate_client_device_with_core_device_entry

AssociateClientDeviceWithCoreDeviceEntryList: TypeAlias = list[
    "capo_greengrassv2.types.associate_client_device_with_core_device_entry.AssociateClientDeviceWithCoreDeviceEntry"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AssociateClientDeviceWithCoreDeviceEntryList) -> list:
    import capo_greengrassv2.types.associate_client_device_with_core_device_entry

    out: list = []
    for item in value:
        out.append(
            capo_greengrassv2.types.associate_client_device_with_core_device_entry._serialize_json(
                item
            )
        )
    return out
