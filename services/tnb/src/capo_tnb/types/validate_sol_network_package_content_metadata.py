"""Generated from Smithy shape ``com.amazonaws.tnb#ValidateSolNetworkPackageContentMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_tnb.types.network_artifact_meta


class ValidateSolNetworkPackageContentMetadata(TypedDict, closed=True):
    nsd: NotRequired["capo_tnb.types.network_artifact_meta.NetworkArtifactMeta"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ValidateSolNetworkPackageContentMetadata:
    out: ValidateSolNetworkPackageContentMetadata = {}  # type: ignore[typeddict-item]
    if data.get("nsd") is not None:
        import capo_tnb.types.network_artifact_meta

        out["nsd"] = capo_tnb.types.network_artifact_meta._deserialize_json(data["nsd"])
    return out
