"""Generated from Smithy shape ``com.amazonaws.eks#StorageConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.block_storage


class StorageConfigResponse(TypedDict, closed=True):
    block_storage: NotRequired["capo_eks.types.block_storage.BlockStorage"]
    """<p>Indicates the current configuration of the block storage capability on your EKS Auto Mode cluster. For example, if the capability is enabled or disabled.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StorageConfigResponse:
    out: StorageConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("blockStorage") is not None:
        import capo_eks.types.block_storage

        out["block_storage"] = capo_eks.types.block_storage._deserialize_json(
            data["blockStorage"]
        )
    return out
