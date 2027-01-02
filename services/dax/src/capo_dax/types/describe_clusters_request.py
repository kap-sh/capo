"""Generated from Smithy shape ``com.amazonaws.dax#DescribeClustersRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dax.types.cluster_name_list
    import capo_dax.types.integer_optional
    import capo_dax.types.string


class DescribeClustersRequest(TypedDict, closed=True):
    cluster_names: NotRequired["capo_dax.types.cluster_name_list.ClusterNameList"]
    """<p>The names of the DAX clusters being described.</p>"""
    max_results: NotRequired["capo_dax.types.integer_optional.IntegerOptional"]
    """<p>The maximum number of results to include in the response. If more results exist than the specified <code>MaxResults</code> value, a token is included in the response so that the remaining results can be retrieved.</p> <p>The value for <code>MaxResults</code> must be between 20 and 100.</p>"""
    next_token: NotRequired["capo_dax.types.string.String"]
    """<p>An optional token returned from a prior request. Use this token for pagination of results from this action. If this parameter is specified, the response includes only results beyond the token, up to the value specified by <code>MaxResults</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeClustersRequest) -> dict:
    out: dict = {}
    if "cluster_names" in value:
        import capo_dax.types.cluster_name_list

        out["ClusterNames"] = capo_dax.types.cluster_name_list._serialize_aws_json_1_1(
            value["cluster_names"]
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
