"""Generated from Smithy shape ``com.amazonaws.backupexternal#ResourceProviderConfigurationForNasShare``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.nas_protocol


class ResourceProviderConfigurationForNasShare(TypedDict, closed=True):
    share_path: "str"
    """NAS share path (e.g., "10.0.0.1:/nfs_share" or "//10.0.0.1/smb_share")."""
    protocol: "capo_backup_external.types.nas_protocol.NasProtocol"
    """The network protocol used to access the network-attached storage (NAS) share."""


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceProviderConfigurationForNasShare) -> dict:
    out: dict = {}
    out["SharePath"] = value["share_path"]
    import capo_backup_external.types.nas_protocol

    out["Protocol"] = capo_backup_external.types.nas_protocol._serialize_json(
        value["protocol"]
    )
    return out


def _deserialize_json(data: dict) -> ResourceProviderConfigurationForNasShare:
    out: ResourceProviderConfigurationForNasShare = {}  # type: ignore[typeddict-item]
    if data.get("SharePath") is not None:
        out["share_path"] = data["SharePath"]
    else:
        out["share_path"] = ""
    if data.get("Protocol") is not None:
        import capo_backup_external.types.nas_protocol

        out["protocol"] = capo_backup_external.types.nas_protocol._deserialize_json(
            data["Protocol"]
        )
    else:
        import typing

        out["protocol"] = typing.cast(
            "capo_backup_external.types.nas_protocol.NasProtocol", ""
        )
    return out
