"""Generated from Smithy shape ``com.amazonaws.pcaconnectorscep#GetChallengeMetadataResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pca_connector_scep.types.challenge_metadata


class GetChallengeMetadataResponse(TypedDict, closed=True):
    challenge_metadata: NotRequired[
        "capo_pca_connector_scep.types.challenge_metadata.ChallengeMetadata"
    ]
    """<p>The metadata for the challenge.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetChallengeMetadataResponse:
    out: GetChallengeMetadataResponse = {}  # type: ignore[typeddict-item]
    if data.get("ChallengeMetadata") is not None:
        import capo_pca_connector_scep.types.challenge_metadata

        out["challenge_metadata"] = (
            capo_pca_connector_scep.types.challenge_metadata._deserialize_json(
                data["ChallengeMetadata"]
            )
        )
    return out
