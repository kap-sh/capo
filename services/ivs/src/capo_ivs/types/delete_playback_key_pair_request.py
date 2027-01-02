"""Generated from Smithy shape ``com.amazonaws.ivs#DeletePlaybackKeyPairRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ivs.types.playback_key_pair_arn


class DeletePlaybackKeyPairRequest(TypedDict, closed=True):
    arn: "capo_ivs.types.playback_key_pair_arn.PlaybackKeyPairArn"
    """<p>ARN of the key pair to be deleted.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeletePlaybackKeyPairRequest) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    return out
