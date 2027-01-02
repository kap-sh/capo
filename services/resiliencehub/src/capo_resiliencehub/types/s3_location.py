"""Generated from Smithy shape ``com.amazonaws.resiliencehub#S3Location``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehub.types.string500


class S3Location(TypedDict, closed=True):
    bucket: NotRequired["capo_resiliencehub.types.string500.String500"]
    """<p>The name of the Amazon S3 bucket.</p>"""
    prefix: NotRequired["capo_resiliencehub.types.string500.String500"]
    """<p>The prefix for the Amazon S3 bucket.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> S3Location:
    out: S3Location = {}  # type: ignore[typeddict-item]
    if data.get("bucket") is not None:
        out["bucket"] = data["bucket"]
    if data.get("prefix") is not None:
        out["prefix"] = data["prefix"]
    return out
