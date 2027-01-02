"""Generated from Smithy shape ``com.amazonaws.configservice#ListConfigurationRecordersRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.configuration_recorder_filter_list
    import capo_config_service.types.max_results
    import capo_config_service.types.next_token


class ListConfigurationRecordersRequest(TypedDict, closed=True):
    filters: NotRequired[
        "capo_config_service.types.configuration_recorder_filter_list.ConfigurationRecorderFilterList"
    ]
    """<p>Filters the results based on a list of <code>ConfigurationRecorderFilter</code> objects that you specify.</p>"""
    max_results: NotRequired["capo_config_service.types.max_results.MaxResults"]
    """<p>The maximum number of results to include in the response.</p>"""
    next_token: NotRequired["capo_config_service.types.next_token.NextToken"]
    """<p>The <code>NextToken</code> string returned on a previous page that you use to get the next page of results in a paginated response.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListConfigurationRecordersRequest) -> dict:
    out: dict = {}
    if "filters" in value:
        import capo_config_service.types.configuration_recorder_filter_list

        out["Filters"] = (
            capo_config_service.types.configuration_recorder_filter_list._serialize_aws_json_1_1(
                value["filters"]
            )
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
