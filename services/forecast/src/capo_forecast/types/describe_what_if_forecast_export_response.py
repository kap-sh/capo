"""Generated from Smithy shape ``com.amazonaws.forecast#DescribeWhatIfForecastExportResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.data_destination
    import capo_forecast.types.format
    import capo_forecast.types.long
    import capo_forecast.types.long_arn
    import capo_forecast.types.long_arn_list
    import capo_forecast.types.message
    import capo_forecast.types.name
    import capo_forecast.types.status
    import capo_forecast.types.timestamp


class DescribeWhatIfForecastExportResponse(TypedDict, closed=True):
    what_if_forecast_export_arn: NotRequired["capo_forecast.types.long_arn.LongArn"]
    """<p>The Amazon Resource Name (ARN) of the what-if forecast export.</p>"""
    what_if_forecast_export_name: NotRequired["capo_forecast.types.name.Name"]
    """<p>The name of the what-if forecast export.</p>"""
    what_if_forecast_arns: NotRequired["capo_forecast.types.long_arn_list.LongArnList"]
    """<p>An array of Amazon Resource Names (ARNs) that represent all of the what-if forecasts exported in this resource.</p>"""
    destination: NotRequired["capo_forecast.types.data_destination.DataDestination"]
    message: NotRequired["capo_forecast.types.message.Message"]
    """<p>If an error occurred, an informational message about the error.</p>"""
    status: NotRequired["capo_forecast.types.status.Status"]
    """<p>The status of the what-if forecast. States include:</p> <ul> <li> <p> <code>ACTIVE</code> </p> </li> <li> <p> <code>CREATE_PENDING</code>, <code>CREATE_IN_PROGRESS</code>, <code>CREATE_FAILED</code> </p> </li> <li> <p> <code>CREATE_STOPPING</code>, <code>CREATE_STOPPED</code> </p> </li> <li> <p> <code>DELETE_PENDING</code>, <code>DELETE_IN_PROGRESS</code>, <code>DELETE_FAILED</code> </p> </li> </ul> <note> <p>The <code>Status</code> of the what-if forecast export must be <code>ACTIVE</code> before you can access the forecast export.</p> </note>"""
    creation_time: NotRequired["capo_forecast.types.timestamp.Timestamp"]
    """<p>When the what-if forecast export was created.</p>"""
    estimated_time_remaining_in_minutes: NotRequired["capo_forecast.types.long.Long"]
    """<p>The approximate time remaining to complete the what-if forecast export, in minutes.</p>"""
    last_modification_time: NotRequired["capo_forecast.types.timestamp.Timestamp"]
    """<p>The last time the resource was modified. The timestamp depends on the status of the job:</p> <ul> <li> <p> <code>CREATE_PENDING</code> - The <code>CreationTime</code>.</p> </li> <li> <p> <code>CREATE_IN_PROGRESS</code> - The current timestamp.</p> </li> <li> <p> <code>CREATE_STOPPING</code> - The current timestamp.</p> </li> <li> <p> <code>CREATE_STOPPED</code> - When the job stopped.</p> </li> <li> <p> <code>ACTIVE</code> or <code>CREATE_FAILED</code> - When the job finished or failed.</p> </li> </ul>"""
    format: NotRequired["capo_forecast.types.format.Format"]
    """<p>The format of the exported data, CSV or PARQUET.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeWhatIfForecastExportResponse:
    out: DescribeWhatIfForecastExportResponse = {}  # type: ignore[typeddict-item]
    if data.get("WhatIfForecastExportArn") is not None:
        out["what_if_forecast_export_arn"] = data["WhatIfForecastExportArn"]
    if data.get("WhatIfForecastExportName") is not None:
        out["what_if_forecast_export_name"] = data["WhatIfForecastExportName"]
    if data.get("WhatIfForecastArns") is not None:
        import capo_forecast.types.long_arn_list

        out["what_if_forecast_arns"] = (
            capo_forecast.types.long_arn_list._deserialize_aws_json_1_1(
                data["WhatIfForecastArns"]
            )
        )
    if data.get("Destination") is not None:
        import capo_forecast.types.data_destination

        out["destination"] = (
            capo_forecast.types.data_destination._deserialize_aws_json_1_1(
                data["Destination"]
            )
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("CreationTime") is not None:
        import capo_forecast.types.timestamp

        out["creation_time"] = capo_forecast.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("EstimatedTimeRemainingInMinutes") is not None:
        out["estimated_time_remaining_in_minutes"] = data[
            "EstimatedTimeRemainingInMinutes"
        ]
    if data.get("LastModificationTime") is not None:
        import capo_forecast.types.timestamp

        out["last_modification_time"] = (
            capo_forecast.types.timestamp._deserialize_aws_json_1_1(
                data["LastModificationTime"]
            )
        )
    if data.get("Format") is not None:
        out["format"] = data["Format"]
    return out
