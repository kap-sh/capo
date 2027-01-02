"""Generated from Smithy shape ``com.amazonaws.cleanrooms#AnalysisSourceMetadata``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_cleanrooms.errors import DeserializationError
from capo_cleanrooms.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cleanrooms.types.analysis_template_artifact_metadata


class AnalysisSourceMetadataArtifactsMember(TypedDict, closed=True):
    artifacts: "capo_cleanrooms.types.analysis_template_artifact_metadata.AnalysisTemplateArtifactMetadata"


AnalysisSourceMetadata: TypeAlias = (
    AnalysisSourceMetadataArtifactsMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AnalysisSourceMetadata:
    if data.get("artifacts") is not None:
        import capo_cleanrooms.types.analysis_template_artifact_metadata

        return {
            "artifacts": capo_cleanrooms.types.analysis_template_artifact_metadata._deserialize_json(
                data["artifacts"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("AnalysisSourceMetadata: no recognized variant key")
