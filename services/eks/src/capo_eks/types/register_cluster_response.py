"""Generated from Smithy shape ``com.amazonaws.eks#RegisterClusterResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.cluster


class RegisterClusterResponse(TypedDict, closed=True):
    cluster: NotRequired["capo_eks.types.cluster.Cluster"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RegisterClusterResponse:
    out: RegisterClusterResponse = {}  # type: ignore[typeddict-item]
    if data.get("cluster") is not None:
        import capo_eks.types.cluster

        out["cluster"] = capo_eks.types.cluster._deserialize_json(data["cluster"])
    return out
