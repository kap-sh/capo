"""Generated from Smithy shape ``com.amazonaws.iot#OTAUpdateFiles``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.ota_update_file

OTAUpdateFiles: TypeAlias = list["capo_iot.types.ota_update_file.OTAUpdateFile"]


# --- restJson1 ser/de ---
def _serialize_json(value: OTAUpdateFiles) -> list:
    import capo_iot.types.ota_update_file

    out: list = []
    for item in value:
        out.append(capo_iot.types.ota_update_file._serialize_json(item))
    return out


def _deserialize_json(data: list) -> OTAUpdateFiles:
    import capo_iot.types.ota_update_file

    out: OTAUpdateFiles = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.ota_update_file._deserialize_json(item))
    return out
