"""Generated from Smithy shape ``com.amazonaws.bedrock#LegalTerm``."""

from typing_extensions import NotRequired, TypedDict


class LegalTerm(TypedDict, closed=True):
    url: NotRequired["str"]
    """<p>URL to the legal term document.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LegalTerm:
    out: LegalTerm = {}  # type: ignore[typeddict-item]
    if data.get("url") is not None:
        out["url"] = data["url"]
    return out
