"""Generated from Smithy shape ``com.amazonaws.backupexternal#ResourceTargetConfigurationForNasFilesystem``."""

from typing_extensions import TypedDict


class ResourceTargetConfigurationForNasFilesystem(TypedDict, closed=True):
    allow_unencrypted_data_transfer: "bool"
    """Specifies whether unencrypted data transfer is allowed for the network-attached storage (NAS) filesystem."""


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceTargetConfigurationForNasFilesystem) -> dict:
    out: dict = {}
    out["AllowUnencryptedDataTransfer"] = value["allow_unencrypted_data_transfer"]
    return out


def _deserialize_json(data: dict) -> ResourceTargetConfigurationForNasFilesystem:
    out: ResourceTargetConfigurationForNasFilesystem = {}  # type: ignore[typeddict-item]
    if data.get("AllowUnencryptedDataTransfer") is not None:
        out["allow_unencrypted_data_transfer"] = data["AllowUnencryptedDataTransfer"]
    else:
        out["allow_unencrypted_data_transfer"] = False
    return out
