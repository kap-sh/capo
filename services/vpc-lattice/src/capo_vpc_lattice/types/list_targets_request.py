"""Generated from Smithy shape ``com.amazonaws.vpclattice#ListTargetsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.max_results
    import capo_vpc_lattice.types.next_token
    import capo_vpc_lattice.types.target_group_identifier
    import capo_vpc_lattice.types.target_list


class ListTargetsRequest(TypedDict, closed=True):
    target_group_identifier: (
        "capo_vpc_lattice.types.target_group_identifier.TargetGroupIdentifier"
    )
    """<p>The ID or ARN of the target group.</p>"""
    max_results: NotRequired["capo_vpc_lattice.types.max_results.MaxResults"]
    """<p>The maximum number of results to return.</p>"""
    next_token: NotRequired["capo_vpc_lattice.types.next_token.NextToken"]
    """<p>A pagination token for the next page of results.</p>"""
    targets: NotRequired["capo_vpc_lattice.types.target_list.TargetList"]
    """<p>The targets.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTargetsRequest) -> dict:
    out: dict = {}
    if "targets" in value:
        import capo_vpc_lattice.types.target_list

        out["targets"] = capo_vpc_lattice.types.target_list._serialize_json(
            value["targets"]
        )
    return out
