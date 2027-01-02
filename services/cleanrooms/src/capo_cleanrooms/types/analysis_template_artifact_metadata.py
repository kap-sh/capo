"""Generated from Smithy shape ``com.amazonaws.cleanrooms#AnalysisTemplateArtifactMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cleanrooms.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cleanrooms.types.hash
    import capo_cleanrooms.types.hash_list


class AnalysisTemplateArtifactMetadata(TypedDict, closed=True):
    entry_point_hash: "capo_cleanrooms.types.hash.Hash"
    """<p> The hash of the entry point for the analysis template artifact metadata.</p>"""
    additional_artifact_hashes: NotRequired["capo_cleanrooms.types.hash_list.HashList"]
    """<p> Additional artifact hashes for the analysis template.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AnalysisTemplateArtifactMetadata:
    out: AnalysisTemplateArtifactMetadata = {}  # type: ignore[typeddict-item]
    if data.get("entryPointHash") is not None:
        import capo_cleanrooms.types.hash

        out["entry_point_hash"] = capo_cleanrooms.types.hash._deserialize_json(
            data["entryPointHash"]
        )
    else:
        raise DeserializationError(
            "AnalysisTemplateArtifactMetadata.entry_point_hash required"
        )
    if data.get("additionalArtifactHashes") is not None:
        import capo_cleanrooms.types.hash_list

        out["additional_artifact_hashes"] = (
            capo_cleanrooms.types.hash_list._deserialize_json(
                data["additionalArtifactHashes"]
            )
        )
    return out
