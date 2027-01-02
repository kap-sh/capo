"""Generated from Smithy shape ``com.amazonaws.configservice#ListConfigurationRecordersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.configuration_recorder_summaries
    import capo_config_service.types.next_token


class ListConfigurationRecordersResponse(TypedDict, closed=True):
    configuration_recorder_summaries: "capo_config_service.types.configuration_recorder_summaries.ConfigurationRecorderSummaries"
    """<p>A list of <code>ConfigurationRecorderSummary</code> objects that includes.</p>"""
    next_token: NotRequired["capo_config_service.types.next_token.NextToken"]
    """<p>The <code>NextToken</code> string returned on a previous page that you use to get the next page of results in a paginated response.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListConfigurationRecordersResponse:
    out: ListConfigurationRecordersResponse = {}  # type: ignore[typeddict-item]
    if data.get("ConfigurationRecorderSummaries") is not None:
        import capo_config_service.types.configuration_recorder_summaries

        out["configuration_recorder_summaries"] = (
            capo_config_service.types.configuration_recorder_summaries._deserialize_aws_json_1_1(
                data["ConfigurationRecorderSummaries"]
            )
        )
    else:
        out["configuration_recorder_summaries"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
