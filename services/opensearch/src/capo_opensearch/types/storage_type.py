"""Generated from Smithy shape ``com.amazonaws.opensearch#StorageType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.storage_sub_type_name
    import capo_opensearch.types.storage_type_limit_list
    import capo_opensearch.types.storage_type_name


class StorageType(TypedDict, closed=True):
    storage_type_name: NotRequired[
        "capo_opensearch.types.storage_type_name.StorageTypeName"
    ]
    """<p>The name of the storage type.</p>"""
    storage_sub_type_name: NotRequired[
        "capo_opensearch.types.storage_sub_type_name.StorageSubTypeName"
    ]
    """<p>The storage sub-type, such as <code>gp3</code> or <code>io1</code>.</p>"""
    storage_type_limits: NotRequired[
        "capo_opensearch.types.storage_type_limit_list.StorageTypeLimitList"
    ]
    """<p>Limits that are applicable for the given storage type.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StorageType:
    out: StorageType = {}  # type: ignore[typeddict-item]
    if data.get("StorageTypeName") is not None:
        out["storage_type_name"] = data["StorageTypeName"]
    if data.get("StorageSubTypeName") is not None:
        out["storage_sub_type_name"] = data["StorageSubTypeName"]
    if data.get("StorageTypeLimits") is not None:
        import capo_opensearch.types.storage_type_limit_list

        out["storage_type_limits"] = (
            capo_opensearch.types.storage_type_limit_list._deserialize_json(
                data["StorageTypeLimits"]
            )
        )
    return out
