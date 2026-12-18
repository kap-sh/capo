"""Generated from Smithy shape ``com.amazonaws.pcaconnectorscep#GetChallengeMetadataRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_pca_connector_scep.types.challenge_arn


class GetChallengeMetadataRequest(TypedDict, closed=True):
    challenge_arn: "capo_pca_connector_scep.types.challenge_arn.ChallengeArn"
    """<p>The Amazon Resource Name (ARN) of the challenge.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetChallengeMetadataRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetChallengeMetadataRequest:
    out: GetChallengeMetadataRequest = {}  # type: ignore[typeddict-item]
    if data.get("ChallengeArn") is not None:
        out["challenge_arn"] = data["ChallengeArn"]
    else:
        out["challenge_arn"] = ""
    return out
