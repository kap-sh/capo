"""Generated from Smithy shape ``com.amazonaws.guardduty#UsageResourceResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.string
    import capo_guardduty.types.total


class UsageResourceResult(TypedDict, closed=True):
    resource: NotRequired["capo_guardduty.types.string.String"]
    """<p>The Amazon Web Services resource that generated usage.</p>"""
    total: NotRequired["capo_guardduty.types.total.Total"]
    """<p>Represents the sum total of usage for the specified resource type.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UsageResourceResult:
    out: UsageResourceResult = {}  # type: ignore[typeddict-item]
    if data.get("resource") is not None:
        out["resource"] = data["resource"]
    if data.get("total") is not None:
        import capo_guardduty.types.total

        out["total"] = capo_guardduty.types.total._deserialize_json(data["total"])
    return out
