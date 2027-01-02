"""Generated from Smithy shape ``com.amazonaws.connect#WorkspacePage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.input_data
    import capo_connect.types.page
    import capo_connect.types.slug


class WorkspacePage(TypedDict, closed=True):
    resource_arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) of the view associated with this page.</p>"""
    page: NotRequired["capo_connect.types.page.Page"]
    """<p>The page identifier. System pages include <code>HOME</code> and <code>AGENT_EXPERIENCE</code>.</p>"""
    slug: NotRequired["capo_connect.types.slug.Slug"]
    """<p>The URL-friendly identifier for the page.</p>"""
    input_data: NotRequired["capo_connect.types.input_data.InputData"]
    """<p>A JSON string containing input parameters passed to the view when the page is rendered.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WorkspacePage:
    out: WorkspacePage = {}  # type: ignore[typeddict-item]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    if data.get("Page") is not None:
        out["page"] = data["Page"]
    if data.get("Slug") is not None:
        out["slug"] = data["Slug"]
    if data.get("InputData") is not None:
        out["input_data"] = data["InputData"]
    return out
