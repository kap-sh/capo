"""Generated from Smithy shape ``com.amazonaws.securitylake#GetDataLakeSourcesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securitylake.types.amazon_resource_name
    import capo_securitylake.types.data_lake_source_list
    import capo_securitylake.types.next_token


class GetDataLakeSourcesResponse(TypedDict, closed=True):
    data_lake_arn: NotRequired[
        "capo_securitylake.types.amazon_resource_name.AmazonResourceName"
    ]
    """<p>The Amazon Resource Name (ARN) created by you to provide to the subscriber. For more information about ARNs and how to use them in policies, see the <a href="https://docs.aws.amazon.com/security-lake/latest/userguide/subscriber-management.html">Amazon Security Lake User Guide</a>.</p>"""
    data_lake_sources: NotRequired[
        "capo_securitylake.types.data_lake_source_list.DataLakeSourceList"
    ]
    """<p>The list of enabled accounts and enabled sources.</p>"""
    next_token: NotRequired["capo_securitylake.types.next_token.NextToken"]
    """<p>Lists if there are more results available. The value of nextToken is a unique pagination token for each page. Repeat the call using the returned token to retrieve the next page. Keep all other arguments unchanged.</p> <p>Each pagination token expires after 24 hours. Using an expired pagination token will return an HTTP 400 InvalidToken error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDataLakeSourcesResponse:
    out: GetDataLakeSourcesResponse = {}  # type: ignore[typeddict-item]
    if data.get("dataLakeArn") is not None:
        out["data_lake_arn"] = data["dataLakeArn"]
    if data.get("dataLakeSources") is not None:
        import capo_securitylake.types.data_lake_source_list

        out["data_lake_sources"] = (
            capo_securitylake.types.data_lake_source_list._deserialize_json(
                data["dataLakeSources"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
