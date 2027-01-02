"""Generated from Smithy shape ``com.amazonaws.finspace#KxSavedownStorageConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace.types.kx_savedown_storage_size
    import capo_finspace.types.kx_savedown_storage_type
    import capo_finspace.types.kx_volume_name


class KxSavedownStorageConfiguration(TypedDict, closed=True):
    type: NotRequired[
        "capo_finspace.types.kx_savedown_storage_type.KxSavedownStorageType"
    ]
    """<p>The type of writeable storage space for temporarily storing your savedown data. The valid values are:</p> <ul> <li> <p>SDS01 – This type represents 3000 IOPS and io2 ebs volume type.</p> </li> </ul>"""
    size: NotRequired[
        "capo_finspace.types.kx_savedown_storage_size.KxSavedownStorageSize"
    ]
    """<p>The size of temporary storage in gibibytes.</p>"""
    volume_name: NotRequired["capo_finspace.types.kx_volume_name.KxVolumeName"]
    """<p> The name of the kdb volume that you want to use as writeable save-down storage for clusters. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: KxSavedownStorageConfiguration) -> dict:
    out: dict = {}
    if "type" in value:
        import capo_finspace.types.kx_savedown_storage_type

        out["type"] = capo_finspace.types.kx_savedown_storage_type._serialize_json(
            value["type"]
        )
    if "size" in value:
        out["size"] = value["size"]
    if "volume_name" in value:
        out["volumeName"] = value["volume_name"]
    return out


def _deserialize_json(data: dict) -> KxSavedownStorageConfiguration:
    out: KxSavedownStorageConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        import capo_finspace.types.kx_savedown_storage_type

        out["type"] = capo_finspace.types.kx_savedown_storage_type._deserialize_json(
            data["type"]
        )
    if data.get("size") is not None:
        out["size"] = data["size"]
    if data.get("volumeName") is not None:
        out["volume_name"] = data["volumeName"]
    return out
