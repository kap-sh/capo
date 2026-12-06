"""Generated from Smithy shape ``com.amazonaws.rds#DescribeBranchesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.branch_list
    import capo_rds.types.marker


class DescribeBranchesResponse(TypedDict, closed=True):
    branches: NotRequired["capo_rds.types.branch_list.BranchList"]
    """<p>A list of branches.</p>"""
    marker: NotRequired["capo_rds.types.marker.Marker"]
    """<p>A pagination token. To get the next page of results, specify it as <code>Marker</code> in your next <code>DescribeBranches</code> request.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: DescribeBranchesResponse, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "branches" in value:
        import capo_rds.types.branch_list

        capo_rds.types.branch_list.serialize_query(
            value["branches"], pairs, f"{key_prefix}Branches"
        )
    if "marker" in value:
        pairs.append((f"{key_prefix}Marker", str(value["marker"])))


def deserialize_query(el: Element) -> DescribeBranchesResponse:
    out: DescribeBranchesResponse = {}  # type: ignore[typeddict-item]
    child_branches = el.find("Branches")
    if child_branches is not None:
        import capo_rds.types.branch_list

        out["branches"] = capo_rds.types.branch_list.deserialize_query(child_branches)
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    return out
