"""Generated from Smithy shape ``com.amazonaws.cleanrooms#AnalysisTemplateArtifactList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.analysis_template_artifact

AnalysisTemplateArtifactList: TypeAlias = list[
    "capo_cleanrooms.types.analysis_template_artifact.AnalysisTemplateArtifact"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalysisTemplateArtifactList) -> list:
    import capo_cleanrooms.types.analysis_template_artifact

    out: list = []
    for item in value:
        out.append(
            capo_cleanrooms.types.analysis_template_artifact._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> AnalysisTemplateArtifactList:
    import capo_cleanrooms.types.analysis_template_artifact

    out: AnalysisTemplateArtifactList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanrooms.types.analysis_template_artifact._deserialize_json(item)
        )
    return out
