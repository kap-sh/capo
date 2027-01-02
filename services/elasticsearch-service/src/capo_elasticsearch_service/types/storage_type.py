"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#StorageType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.storage_sub_type_name
    import capo_elasticsearch_service.types.storage_type_limit_list
    import capo_elasticsearch_service.types.storage_type_name


class StorageType(TypedDict, closed=True):
    storage_type_name: NotRequired[
        "capo_elasticsearch_service.types.storage_type_name.StorageTypeName"
    ]
    storage_sub_type_name: NotRequired[
        "capo_elasticsearch_service.types.storage_sub_type_name.StorageSubTypeName"
    ]
    storage_type_limits: NotRequired[
        "capo_elasticsearch_service.types.storage_type_limit_list.StorageTypeLimitList"
    ]
    """<p>List of limits that are applicable for given storage type. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StorageType:
    out: StorageType = {}  # type: ignore[typeddict-item]
    if data.get("StorageTypeName") is not None:
        out["storage_type_name"] = data["StorageTypeName"]
    if data.get("StorageSubTypeName") is not None:
        out["storage_sub_type_name"] = data["StorageSubTypeName"]
    if data.get("StorageTypeLimits") is not None:
        import capo_elasticsearch_service.types.storage_type_limit_list

        out["storage_type_limits"] = (
            capo_elasticsearch_service.types.storage_type_limit_list._deserialize_json(
                data["StorageTypeLimits"]
            )
        )
    return out
