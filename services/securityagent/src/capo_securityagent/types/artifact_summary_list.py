"""Generated from Smithy shape ``com.amazonaws.securityagent#ArtifactSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.artifact_summary

ArtifactSummaryList: TypeAlias = list[
    "capo_securityagent.types.artifact_summary.ArtifactSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ArtifactSummaryList:
    import capo_securityagent.types.artifact_summary

    out: ArtifactSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityagent.types.artifact_summary._deserialize_json(item))
    return out
