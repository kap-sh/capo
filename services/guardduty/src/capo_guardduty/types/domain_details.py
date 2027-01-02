"""Generated from Smithy shape ``com.amazonaws.guardduty#DomainDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.string


class DomainDetails(TypedDict, closed=True):
    domain: NotRequired["capo_guardduty.types.string.String"]
    """<p>The domain information for the Amazon Web Services API call.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DomainDetails:
    out: DomainDetails = {}  # type: ignore[typeddict-item]
    if data.get("domain") is not None:
        out["domain"] = data["domain"]
    return out
