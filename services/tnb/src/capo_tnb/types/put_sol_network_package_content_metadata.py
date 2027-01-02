"""Generated from Smithy shape ``com.amazonaws.tnb#PutSolNetworkPackageContentMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_tnb.types.network_artifact_meta


class PutSolNetworkPackageContentMetadata(TypedDict, closed=True):
    nsd: NotRequired["capo_tnb.types.network_artifact_meta.NetworkArtifactMeta"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutSolNetworkPackageContentMetadata:
    out: PutSolNetworkPackageContentMetadata = {}  # type: ignore[typeddict-item]
    if data.get("nsd") is not None:
        import capo_tnb.types.network_artifact_meta

        out["nsd"] = capo_tnb.types.network_artifact_meta._deserialize_json(data["nsd"])
    return out
