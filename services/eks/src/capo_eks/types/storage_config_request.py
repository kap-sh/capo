"""Generated from Smithy shape ``com.amazonaws.eks#StorageConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.block_storage


class StorageConfigRequest(TypedDict, closed=True):
    block_storage: NotRequired["capo_eks.types.block_storage.BlockStorage"]
    """<p>Request to configure EBS Block Storage settings for your EKS Auto Mode cluster.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StorageConfigRequest) -> dict:
    out: dict = {}
    if "block_storage" in value:
        import capo_eks.types.block_storage

        out["blockStorage"] = capo_eks.types.block_storage._serialize_json(
            value["block_storage"]
        )
    return out
