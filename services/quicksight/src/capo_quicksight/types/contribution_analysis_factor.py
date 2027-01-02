"""Generated from Smithy shape ``com.amazonaws.quicksight#ContributionAnalysisFactor``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.limited_string


class ContributionAnalysisFactor(TypedDict, closed=True):
    field_name: NotRequired["capo_quicksight.types.limited_string.LimitedString"]
    """<p>The field name of the <code>ContributionAnalysisFactor</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ContributionAnalysisFactor) -> dict:
    out: dict = {}
    if "field_name" in value:
        out["FieldName"] = value["field_name"]
    return out


def _deserialize_json(data: dict) -> ContributionAnalysisFactor:
    out: ContributionAnalysisFactor = {}  # type: ignore[typeddict-item]
    if data.get("FieldName") is not None:
        out["field_name"] = data["FieldName"]
    return out
