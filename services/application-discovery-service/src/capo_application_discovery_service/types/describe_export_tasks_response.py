"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#DescribeExportTasksResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_discovery_service.types.exports_info
    import capo_application_discovery_service.types.next_token


class DescribeExportTasksResponse(TypedDict, closed=True):
    exports_info: NotRequired[
        "capo_application_discovery_service.types.exports_info.ExportsInfo"
    ]
    """<p>Contains one or more sets of export request details. When the status of a request is <code>SUCCEEDED</code>, the response includes a URL for an Amazon S3 bucket where you can view the data in a CSV file.</p>"""
    next_token: NotRequired[
        "capo_application_discovery_service.types.next_token.NextToken"
    ]
    """<p>The <code>nextToken</code> value to include in a future <code>DescribeExportTasks</code> request. When the results of a <code>DescribeExportTasks</code> request exceed <code>maxResults</code>, this value can be used to retrieve the next page of results. This value is null when there are no more results to return.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeExportTasksResponse:
    out: DescribeExportTasksResponse = {}  # type: ignore[typeddict-item]
    if data.get("exportsInfo") is not None:
        import capo_application_discovery_service.types.exports_info

        out["exports_info"] = (
            capo_application_discovery_service.types.exports_info._deserialize_aws_json_1_1(
                data["exportsInfo"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
