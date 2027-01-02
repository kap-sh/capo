"""Generated from Smithy shape ``com.amazonaws.guardduty#ListCoverageResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.coverage_resources
    import capo_guardduty.types.string


class ListCoverageResponse(TypedDict, closed=True):
    resources: NotRequired["capo_guardduty.types.coverage_resources.CoverageResources"]
    """<p>A list of resources and their attributes providing cluster details.</p>"""
    next_token: NotRequired["capo_guardduty.types.string.String"]
    """<p>The pagination parameter to be used on the next list operation to retrieve more items.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCoverageResponse:
    out: ListCoverageResponse = {}  # type: ignore[typeddict-item]
    if data.get("resources") is not None:
        import capo_guardduty.types.coverage_resources

        out["resources"] = capo_guardduty.types.coverage_resources._deserialize_json(
            data["resources"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
