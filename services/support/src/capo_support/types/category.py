"""Generated from Smithy shape ``com.amazonaws.support#Category``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_support.types.category_code
    import capo_support.types.category_name


class Category(TypedDict, closed=True):
    code: NotRequired["capo_support.types.category_code.CategoryCode"]
    """<p>The category code for the support case.</p>"""
    name: NotRequired["capo_support.types.category_name.CategoryName"]
    """<p>The category name for the support case.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Category:
    out: Category = {}  # type: ignore[typeddict-item]
    if data.get("code") is not None:
        out["code"] = data["code"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    return out
