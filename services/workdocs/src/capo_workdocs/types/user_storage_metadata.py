"""Generated from Smithy shape ``com.amazonaws.workdocs#UserStorageMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workdocs.types.size_type
    import capo_workdocs.types.storage_rule_type


class UserStorageMetadata(TypedDict, closed=True):
    storage_utilized_in_bytes: NotRequired["capo_workdocs.types.size_type.SizeType"]
    """<p>The amount of storage used, in bytes.</p>"""
    storage_rule: NotRequired["capo_workdocs.types.storage_rule_type.StorageRuleType"]
    """<p>The storage for a user.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UserStorageMetadata:
    out: UserStorageMetadata = {}  # type: ignore[typeddict-item]
    if data.get("StorageUtilizedInBytes") is not None:
        out["storage_utilized_in_bytes"] = data["StorageUtilizedInBytes"]
    if data.get("StorageRule") is not None:
        import capo_workdocs.types.storage_rule_type

        out["storage_rule"] = capo_workdocs.types.storage_rule_type._deserialize_json(
            data["StorageRule"]
        )
    return out
