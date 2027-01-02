"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#OpenSearchDataSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.open_search_data_source_name
    import capo_cloudwatch_logs.types.open_search_resource_status


class OpenSearchDataSource(TypedDict, closed=True):
    data_source_name: NotRequired[
        "capo_cloudwatch_logs.types.open_search_data_source_name.OpenSearchDataSourceName"
    ]
    """<p>The name of the OpenSearch Service data source.</p>"""
    status: NotRequired[
        "capo_cloudwatch_logs.types.open_search_resource_status.OpenSearchResourceStatus"
    ]
    """<p>This structure contains information about the status of this OpenSearch Service resource.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> OpenSearchDataSource:
    out: OpenSearchDataSource = {}  # type: ignore[typeddict-item]
    if data.get("dataSourceName") is not None:
        out["data_source_name"] = data["dataSourceName"]
    if data.get("status") is not None:
        import capo_cloudwatch_logs.types.open_search_resource_status

        out["status"] = (
            capo_cloudwatch_logs.types.open_search_resource_status._deserialize_aws_json_1_1(
                data["status"]
            )
        )
    return out
