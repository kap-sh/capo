"""Generated from Smithy shape ``com.amazonaws.amplifybackend#ListS3BucketsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifybackend.types.__string


class ListS3BucketsRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>Reserved for future use.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListS3BucketsRequest) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
