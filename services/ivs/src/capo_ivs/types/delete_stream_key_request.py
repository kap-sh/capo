"""Generated from Smithy shape ``com.amazonaws.ivs#DeleteStreamKeyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ivs.types.stream_key_arn


class DeleteStreamKeyRequest(TypedDict, closed=True):
    arn: "capo_ivs.types.stream_key_arn.StreamKeyArn"
    """<p>ARN of the stream key to be deleted.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteStreamKeyRequest) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    return out
