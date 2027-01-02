"""Generated from Smithy shape ``com.amazonaws.guardduty#CoverageFilterCondition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.equals
    import capo_guardduty.types.not_equals


class CoverageFilterCondition(TypedDict, closed=True):
    equals: NotRequired["capo_guardduty.types.equals.Equals"]
    """<p>Represents an equal condition that is applied to a single field while retrieving the coverage details.</p>"""
    not_equals: NotRequired["capo_guardduty.types.not_equals.NotEquals"]
    """<p>Represents a not equal condition that is applied to a single field while retrieving the coverage details.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CoverageFilterCondition) -> dict:
    out: dict = {}
    if "equals" in value:
        import capo_guardduty.types.equals

        out["equals"] = capo_guardduty.types.equals._serialize_json(value["equals"])
    if "not_equals" in value:
        import capo_guardduty.types.not_equals

        out["notEquals"] = capo_guardduty.types.not_equals._serialize_json(
            value["not_equals"]
        )
    return out
