"""Generated from Smithy shape ``com.amazonaws.fsx#DescribeDataRepositoryAssociationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.data_repository_association_ids
    import capo_fsx.types.filters
    import capo_fsx.types.limited_max_results
    import capo_fsx.types.next_token


class DescribeDataRepositoryAssociationsRequest(TypedDict, closed=True):
    association_ids: NotRequired[
        "capo_fsx.types.data_repository_association_ids.DataRepositoryAssociationIds"
    ]
    """<p>IDs of the data repository associations whose descriptions you want to retrieve (String).</p>"""
    filters: NotRequired["capo_fsx.types.filters.Filters"]
    max_results: NotRequired["capo_fsx.types.limited_max_results.LimitedMaxResults"]
    """<p>The maximum number of resources to return in the response. This value must be an integer greater than zero.</p>"""
    next_token: NotRequired["capo_fsx.types.next_token.NextToken"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeDataRepositoryAssociationsRequest) -> dict:
    out: dict = {}
    if "association_ids" in value:
        import capo_fsx.types.data_repository_association_ids

        out["AssociationIds"] = (
            capo_fsx.types.data_repository_association_ids._serialize_aws_json_1_1(
                value["association_ids"]
            )
        )
    if "filters" in value:
        import capo_fsx.types.filters

        out["Filters"] = capo_fsx.types.filters._serialize_aws_json_1_1(
            value["filters"]
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
