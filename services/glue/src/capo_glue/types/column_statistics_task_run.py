"""Generated from Smithy shape ``com.amazonaws.glue#ColumnStatisticsTaskRun``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.account_id
    import capo_glue.types.catalog_id_string
    import capo_glue.types.column_name_list
    import capo_glue.types.column_statistics_state
    import capo_glue.types.computation_type
    import capo_glue.types.crawler_security_configuration
    import capo_glue.types.database_name
    import capo_glue.types.description_string
    import capo_glue.types.hash_string
    import capo_glue.types.name_string
    import capo_glue.types.non_negative_double
    import capo_glue.types.positive_integer
    import capo_glue.types.role
    import capo_glue.types.sample_size_percentage
    import capo_glue.types.table_name
    import capo_glue.types.timestamp


class ColumnStatisticsTaskRun(TypedDict, closed=True):
    customer_id: NotRequired["capo_glue.types.account_id.AccountId"]
    """<p>The Amazon Web Services account ID.</p>"""
    column_statistics_task_run_id: NotRequired["capo_glue.types.hash_string.HashString"]
    """<p>The identifier for the particular column statistics task run.</p>"""
    database_name: NotRequired["capo_glue.types.database_name.DatabaseName"]
    """<p>The database where the table resides.</p>"""
    table_name: NotRequired["capo_glue.types.table_name.TableName"]
    """<p>The name of the table for which column statistics is generated.</p>"""
    column_name_list: NotRequired["capo_glue.types.column_name_list.ColumnNameList"]
    """<p>A list of the column names. If none is supplied, all column names for the table will be used by default.</p>"""
    catalog_id: NotRequired["capo_glue.types.catalog_id_string.CatalogIdString"]
    """<p>The ID of the Data Catalog where the table resides. If none is supplied, the Amazon Web Services account ID is used by default.</p>"""
    role: NotRequired["capo_glue.types.role.Role"]
    """<p>The IAM role that the service assumes to generate statistics.</p>"""
    sample_size: "capo_glue.types.sample_size_percentage.SampleSizePercentage"
    """<p>The percentage of rows used to generate statistics. If none is supplied, the entire table will be used to generate stats.</p>"""
    security_configuration: NotRequired[
        "capo_glue.types.crawler_security_configuration.CrawlerSecurityConfiguration"
    ]
    """<p>Name of the security configuration that is used to encrypt CloudWatch logs for the column stats task run.</p>"""
    number_of_workers: "capo_glue.types.positive_integer.PositiveInteger"
    """<p>The number of workers used to generate column statistics. The job is preconfigured to autoscale up to 25 instances.</p>"""
    worker_type: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>The type of workers being used for generating stats. The default is <code>g.1x</code>.</p>"""
    computation_type: NotRequired["capo_glue.types.computation_type.ComputationType"]
    """<p>The type of column statistics computation.</p>"""
    status: NotRequired["capo_glue.types.column_statistics_state.ColumnStatisticsState"]
    """<p>The status of the task run.</p>"""
    creation_time: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>The time that this task was created.</p>"""
    last_updated: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>The last point in time when this task was modified.</p>"""
    start_time: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>The start time of the task.</p>"""
    end_time: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>The end time of the task.</p>"""
    error_message: NotRequired["capo_glue.types.description_string.DescriptionString"]
    """<p>The error message for the job.</p>"""
    dpu_seconds: "capo_glue.types.non_negative_double.NonNegativeDouble"
    """<p>The calculated DPU usage in seconds for all autoscaled workers.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ColumnStatisticsTaskRun:
    out: ColumnStatisticsTaskRun = {}  # type: ignore[typeddict-item]
    if data.get("CustomerId") is not None:
        out["customer_id"] = data["CustomerId"]
    if data.get("ColumnStatisticsTaskRunId") is not None:
        out["column_statistics_task_run_id"] = data["ColumnStatisticsTaskRunId"]
    if data.get("DatabaseName") is not None:
        out["database_name"] = data["DatabaseName"]
    if data.get("TableName") is not None:
        out["table_name"] = data["TableName"]
    if data.get("ColumnNameList") is not None:
        import capo_glue.types.column_name_list

        out["column_name_list"] = (
            capo_glue.types.column_name_list._deserialize_aws_json_1_1(
                data["ColumnNameList"]
            )
        )
    if data.get("CatalogID") is not None:
        out["catalog_id"] = data["CatalogID"]
    if data.get("Role") is not None:
        out["role"] = data["Role"]
    if data.get("SampleSize") is not None:
        out["sample_size"] = float(data["SampleSize"])
    else:
        out["sample_size"] = 0
    if data.get("SecurityConfiguration") is not None:
        out["security_configuration"] = data["SecurityConfiguration"]
    if data.get("NumberOfWorkers") is not None:
        out["number_of_workers"] = data["NumberOfWorkers"]
    else:
        out["number_of_workers"] = 0
    if data.get("WorkerType") is not None:
        out["worker_type"] = data["WorkerType"]
    if data.get("ComputationType") is not None:
        import capo_glue.types.computation_type

        out["computation_type"] = (
            capo_glue.types.computation_type._deserialize_aws_json_1_1(
                data["ComputationType"]
            )
        )
    if data.get("Status") is not None:
        import capo_glue.types.column_statistics_state

        out["status"] = (
            capo_glue.types.column_statistics_state._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_glue.types.timestamp

        out["creation_time"] = capo_glue.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("LastUpdated") is not None:
        import capo_glue.types.timestamp

        out["last_updated"] = capo_glue.types.timestamp._deserialize_aws_json_1_1(
            data["LastUpdated"]
        )
    if data.get("StartTime") is not None:
        import capo_glue.types.timestamp

        out["start_time"] = capo_glue.types.timestamp._deserialize_aws_json_1_1(
            data["StartTime"]
        )
    if data.get("EndTime") is not None:
        import capo_glue.types.timestamp

        out["end_time"] = capo_glue.types.timestamp._deserialize_aws_json_1_1(
            data["EndTime"]
        )
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    if data.get("DPUSeconds") is not None:
        out["dpu_seconds"] = float(data["DPUSeconds"])
    else:
        out["dpu_seconds"] = 0
    return out
