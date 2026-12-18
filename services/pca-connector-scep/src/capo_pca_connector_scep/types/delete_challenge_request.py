"""Generated from Smithy shape ``com.amazonaws.pcaconnectorscep#DeleteChallengeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_pca_connector_scep.types.challenge_arn


class DeleteChallengeRequest(TypedDict, closed=True):
    challenge_arn: "capo_pca_connector_scep.types.challenge_arn.ChallengeArn"
    """<p>The Amazon Resource Name (ARN) of the challenge password to delete.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteChallengeRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteChallengeRequest:
    out: DeleteChallengeRequest = {}  # type: ignore[typeddict-item]
    if data.get("ChallengeArn") is not None:
        out["challenge_arn"] = data["ChallengeArn"]
    else:
        out["challenge_arn"] = ""
    return out
