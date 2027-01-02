"""Generated from Smithy shape ``com.amazonaws.greengrassv2#DisassociateClientDeviceFromCoreDeviceEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_greengrassv2.types.disassociate_client_device_from_core_device_entry

DisassociateClientDeviceFromCoreDeviceEntryList: TypeAlias = list[
    "capo_greengrassv2.types.disassociate_client_device_from_core_device_entry.DisassociateClientDeviceFromCoreDeviceEntry"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DisassociateClientDeviceFromCoreDeviceEntryList) -> list:
    import capo_greengrassv2.types.disassociate_client_device_from_core_device_entry

    out: list = []
    for item in value:
        out.append(
            capo_greengrassv2.types.disassociate_client_device_from_core_device_entry._serialize_json(
                item
            )
        )
    return out
