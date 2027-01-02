"""Generated from Smithy shape ``com.amazonaws.cleanrooms#Hash``."""

from typing_extensions import NotRequired, TypedDict


class Hash(TypedDict, closed=True):
    sha256: NotRequired["str"]
    """<p> The SHA-256 hash value.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Hash:
    out: Hash = {}  # type: ignore[typeddict-item]
    if data.get("sha256") is not None:
        out["sha256"] = data["sha256"]
    return out
