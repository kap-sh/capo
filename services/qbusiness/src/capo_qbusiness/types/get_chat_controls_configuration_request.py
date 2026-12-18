"""Generated from Smithy shape ``com.amazonaws.qbusiness#GetChatControlsConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.application_id
    import capo_qbusiness.types.max_results_integer_for_get_topic_configurations
    import capo_qbusiness.types.next_token


class GetChatControlsConfigurationRequest(TypedDict, closed=True):
    application_id: "capo_qbusiness.types.application_id.ApplicationId"
    """<p>The identifier of the application for which the chat controls are configured.</p>"""
    max_results: NotRequired[
        "capo_qbusiness.types.max_results_integer_for_get_topic_configurations.MaxResultsIntegerForGetTopicConfigurations"
    ]
    """<p>The maximum number of configured chat controls to return.</p>"""
    next_token: NotRequired["capo_qbusiness.types.next_token.NextToken"]
    """<p>If the <code>maxResults</code> response was incomplete because there is more data to retrieve, Amazon Q Business returns a pagination token in the response. You can use this pagination token to retrieve the next set of Amazon Q Business chat controls configured.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetChatControlsConfigurationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetChatControlsConfigurationRequest:
    out: GetChatControlsConfigurationRequest = {}  # type: ignore[typeddict-item]
    if data.get("applicationId") is not None:
        out["application_id"] = data["applicationId"]
    else:
        out["application_id"] = ""
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
