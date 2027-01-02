"""Generated from Smithy shape ``com.amazonaws.pcaconnectorscep#ChallengeMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pca_connector_scep.types.challenge_metadata_summary

ChallengeMetadataList: TypeAlias = list[
    "capo_pca_connector_scep.types.challenge_metadata_summary.ChallengeMetadataSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ChallengeMetadataList:
    import capo_pca_connector_scep.types.challenge_metadata_summary

    out: ChallengeMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_pca_connector_scep.types.challenge_metadata_summary._deserialize_json(
                item
            )
        )
    return out
