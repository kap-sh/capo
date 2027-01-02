"""Generated from Smithy shape ``com.amazonaws.applicationinsights#ListComponentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_insights.types.application_component_list
    import capo_application_insights.types.pagination_token


class ListComponentsResponse(TypedDict, closed=True):
    application_component_list: NotRequired[
        "capo_application_insights.types.application_component_list.ApplicationComponentList"
    ]
    """<p>The list of application components.</p>"""
    next_token: NotRequired[
        "capo_application_insights.types.pagination_token.PaginationToken"
    ]
    """<p>The token to request the next page of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListComponentsResponse:
    out: ListComponentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationComponentList") is not None:
        import capo_application_insights.types.application_component_list

        out["application_component_list"] = (
            capo_application_insights.types.application_component_list._deserialize_aws_json_1_1(
                data["ApplicationComponentList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListComponentsResponse:
    out: ListComponentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationComponentList") is not None:
        import capo_application_insights.types.application_component_list

        out["application_component_list"] = (
            capo_application_insights.types.application_component_list._deserialize_cbor(
                data["ApplicationComponentList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
