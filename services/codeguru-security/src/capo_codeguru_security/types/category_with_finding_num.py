"""Generated from Smithy shape ``com.amazonaws.codegurusecurity#CategoryWithFindingNum``."""

from typing_extensions import NotRequired, TypedDict


class CategoryWithFindingNum(TypedDict, closed=True):
    category_name: NotRequired["str"]
    """<p>The name of the finding category. A finding category is determined by the detector that detected the finding.</p>"""
    finding_number: NotRequired["int"]
    """<p>The number of open findings in the category.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CategoryWithFindingNum:
    out: CategoryWithFindingNum = {}  # type: ignore[typeddict-item]
    if data.get("categoryName") is not None:
        out["category_name"] = data["categoryName"]
    if data.get("findingNumber") is not None:
        out["finding_number"] = data["findingNumber"]
    return out
