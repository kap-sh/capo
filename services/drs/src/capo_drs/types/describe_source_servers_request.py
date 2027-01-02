"""Generated from Smithy shape ``com.amazonaws.drs#DescribeSourceServersRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.describe_source_servers_request_filters
    import capo_drs.types.pagination_token
    import capo_drs.types.strictly_positive_integer


class DescribeSourceServersRequest(TypedDict, closed=True):
    filters: NotRequired[
        "capo_drs.types.describe_source_servers_request_filters.DescribeSourceServersRequestFilters"
    ]
    """<p>A set of filters by which to return Source Servers.</p>"""
    max_results: NotRequired[
        "capo_drs.types.strictly_positive_integer.StrictlyPositiveInteger"
    ]
    """<p>Maximum number of Source Servers to retrieve.</p>"""
    next_token: NotRequired["capo_drs.types.pagination_token.PaginationToken"]
    """<p>The token of the next Source Server to retrieve.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeSourceServersRequest) -> dict:
    out: dict = {}
    if "filters" in value:
        import capo_drs.types.describe_source_servers_request_filters

        out["filters"] = (
            capo_drs.types.describe_source_servers_request_filters._serialize_json(
                value["filters"]
            )
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
