"""Generated from Smithy shape ``com.amazonaws.applicationinsights#ListApplicationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_insights.types.application_info_list
    import capo_application_insights.types.pagination_token


class ListApplicationsResponse(TypedDict, closed=True):
    application_info_list: NotRequired[
        "capo_application_insights.types.application_info_list.ApplicationInfoList"
    ]
    """<p>The list of applications.</p>"""
    next_token: NotRequired[
        "capo_application_insights.types.pagination_token.PaginationToken"
    ]
    """<p>The token used to retrieve the next page of results. This value is <code>null</code> when there are no more results to return. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListApplicationsResponse:
    out: ListApplicationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationInfoList") is not None:
        import capo_application_insights.types.application_info_list

        out["application_info_list"] = (
            capo_application_insights.types.application_info_list._deserialize_aws_json_1_1(
                data["ApplicationInfoList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListApplicationsResponse:
    out: ListApplicationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationInfoList") is not None:
        import capo_application_insights.types.application_info_list

        out["application_info_list"] = (
            capo_application_insights.types.application_info_list._deserialize_cbor(
                data["ApplicationInfoList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
