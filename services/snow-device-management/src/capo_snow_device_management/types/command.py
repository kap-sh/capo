"""Generated from Smithy shape ``com.amazonaws.snowdevicemanagement#Command``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_snow_device_management.errors import SerializationError
from capo_snow_device_management.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_snow_device_management.types.reboot
    import capo_snow_device_management.types.unlock


class CommandUnlockMember(TypedDict, closed=True):
    unlock: "capo_snow_device_management.types.unlock.Unlock"


class CommandRebootMember(TypedDict, closed=True):
    reboot: "capo_snow_device_management.types.reboot.Reboot"


Command: TypeAlias = CommandUnlockMember | CommandRebootMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: Command) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"Command: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "unlock" in value:
        import capo_snow_device_management.types.unlock

        return {
            "unlock": capo_snow_device_management.types.unlock._serialize_json(
                value["unlock"]
            )
        }
    elif "reboot" in value:
        import capo_snow_device_management.types.reboot

        return {
            "reboot": capo_snow_device_management.types.reboot._serialize_json(
                value["reboot"]
            )
        }
    else:
        raise SerializationError("Command: no variant present")
