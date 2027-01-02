"""Generated from Smithy shape ``com.amazonaws.applicationinsights#ListLogPatternSetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_insights.types.account_id
    import capo_application_insights.types.log_pattern_set_list
    import capo_application_insights.types.pagination_token
    import capo_application_insights.types.resource_group_name


class ListLogPatternSetsResponse(TypedDict, closed=True):
    resource_group_name: NotRequired[
        "capo_application_insights.types.resource_group_name.ResourceGroupName"
    ]
    """<p>The name of the resource group.</p>"""
    account_id: NotRequired["capo_application_insights.types.account_id.AccountId"]
    """<p>The Amazon Web Services account ID for the resource group owner.</p>"""
    log_pattern_sets: NotRequired[
        "capo_application_insights.types.log_pattern_set_list.LogPatternSetList"
    ]
    """<p>The list of log pattern sets.</p>"""
    next_token: NotRequired[
        "capo_application_insights.types.pagination_token.PaginationToken"
    ]
    """<p>The token used to retrieve the next page of results. This value is <code>null</code> when there are no more results to return. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListLogPatternSetsResponse:
    out: ListLogPatternSetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResourceGroupName") is not None:
        out["resource_group_name"] = data["ResourceGroupName"]
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    if data.get("LogPatternSets") is not None:
        import capo_application_insights.types.log_pattern_set_list

        out["log_pattern_sets"] = (
            capo_application_insights.types.log_pattern_set_list._deserialize_aws_json_1_1(
                data["LogPatternSets"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListLogPatternSetsResponse:
    out: ListLogPatternSetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResourceGroupName") is not None:
        out["resource_group_name"] = data["ResourceGroupName"]
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    if data.get("LogPatternSets") is not None:
        import capo_application_insights.types.log_pattern_set_list

        out["log_pattern_sets"] = (
            capo_application_insights.types.log_pattern_set_list._deserialize_cbor(
                data["LogPatternSets"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
