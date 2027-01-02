"""Generated from Smithy shape ``com.amazonaws.applicationinsights#ListConfigurationHistoryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_insights.types.configuration_event_list
    import capo_application_insights.types.pagination_token


class ListConfigurationHistoryResponse(TypedDict, closed=True):
    event_list: NotRequired[
        "capo_application_insights.types.configuration_event_list.ConfigurationEventList"
    ]
    """<p> The list of configuration events and their corresponding details. </p>"""
    next_token: NotRequired[
        "capo_application_insights.types.pagination_token.PaginationToken"
    ]
    """<p>The <code>NextToken</code> value to include in a future <code>ListConfigurationHistory</code> request. When the results of a <code>ListConfigurationHistory</code> request exceed <code>MaxResults</code>, this value can be used to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListConfigurationHistoryResponse:
    out: ListConfigurationHistoryResponse = {}  # type: ignore[typeddict-item]
    if data.get("EventList") is not None:
        import capo_application_insights.types.configuration_event_list

        out["event_list"] = (
            capo_application_insights.types.configuration_event_list._deserialize_aws_json_1_1(
                data["EventList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListConfigurationHistoryResponse:
    out: ListConfigurationHistoryResponse = {}  # type: ignore[typeddict-item]
    if data.get("EventList") is not None:
        import capo_application_insights.types.configuration_event_list

        out["event_list"] = (
            capo_application_insights.types.configuration_event_list._deserialize_cbor(
                data["EventList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
