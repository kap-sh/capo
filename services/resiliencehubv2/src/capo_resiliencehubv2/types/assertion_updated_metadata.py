"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#AssertionUpdatedMetadata``."""

from typing_extensions import NotRequired, TypedDict


class AssertionUpdatedMetadata(TypedDict, closed=True):
    assertion_id: NotRequired["str"]
    """<p>The unique identifier of the updated assertion.</p>"""
    assertion_name: NotRequired["str"]
    """<p>The name of the updated assertion.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssertionUpdatedMetadata:
    out: AssertionUpdatedMetadata = {}  # type: ignore[typeddict-item]
    if data.get("assertionId") is not None:
        out["assertion_id"] = data["assertionId"]
    if data.get("assertionName") is not None:
        out["assertion_name"] = data["assertionName"]
    return out
