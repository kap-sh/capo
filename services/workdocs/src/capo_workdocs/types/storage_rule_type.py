"""Generated from Smithy shape ``com.amazonaws.workdocs#StorageRuleType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workdocs.types.positive_size_type
    import capo_workdocs.types.storage_type


class StorageRuleType(TypedDict, closed=True):
    storage_allocated_in_bytes: NotRequired[
        "capo_workdocs.types.positive_size_type.PositiveSizeType"
    ]
    """<p>The amount of storage allocated, in bytes.</p>"""
    storage_type: NotRequired["capo_workdocs.types.storage_type.StorageType"]
    """<p>The type of storage.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StorageRuleType) -> dict:
    out: dict = {}
    if "storage_allocated_in_bytes" in value:
        out["StorageAllocatedInBytes"] = value["storage_allocated_in_bytes"]
    if "storage_type" in value:
        import capo_workdocs.types.storage_type

        out["StorageType"] = capo_workdocs.types.storage_type._serialize_json(
            value["storage_type"]
        )
    return out


def _deserialize_json(data: dict) -> StorageRuleType:
    out: StorageRuleType = {}  # type: ignore[typeddict-item]
    if data.get("StorageAllocatedInBytes") is not None:
        out["storage_allocated_in_bytes"] = data["StorageAllocatedInBytes"]
    if data.get("StorageType") is not None:
        import capo_workdocs.types.storage_type

        out["storage_type"] = capo_workdocs.types.storage_type._deserialize_json(
            data["StorageType"]
        )
    return out
