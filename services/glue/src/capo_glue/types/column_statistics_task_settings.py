"""Generated from Smithy shape ``com.amazonaws.glue#ColumnStatisticsTaskSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.catalog_id_string
    import capo_glue.types.column_name_list
    import capo_glue.types.crawler_security_configuration
    import capo_glue.types.database_name
    import capo_glue.types.execution_attempt
    import capo_glue.types.role
    import capo_glue.types.sample_size_percentage
    import capo_glue.types.schedule
    import capo_glue.types.schedule_type
    import capo_glue.types.setting_source
    import capo_glue.types.table_name


class ColumnStatisticsTaskSettings(TypedDict, closed=True):
    database_name: NotRequired["capo_glue.types.database_name.DatabaseName"]
    """<p>The name of the database where the table resides.</p>"""
    table_name: NotRequired["capo_glue.types.table_name.TableName"]
    """<p>The name of the table for which to generate column statistics.</p>"""
    schedule: NotRequired["capo_glue.types.schedule.Schedule"]
    """<p>A schedule for running the column statistics, specified in CRON syntax.</p>"""
    column_name_list: NotRequired["capo_glue.types.column_name_list.ColumnNameList"]
    """<p>A list of column names for which to run statistics.</p>"""
    catalog_id: NotRequired["capo_glue.types.catalog_id_string.CatalogIdString"]
    """<p>The ID of the Data Catalog in which the database resides.</p>"""
    role: NotRequired["capo_glue.types.role.Role"]
    """<p>The role used for running the column statistics.</p>"""
    sample_size: "capo_glue.types.sample_size_percentage.SampleSizePercentage"
    """<p>The percentage of data to sample.</p>"""
    security_configuration: NotRequired[
        "capo_glue.types.crawler_security_configuration.CrawlerSecurityConfiguration"
    ]
    """<p>Name of the security configuration that is used to encrypt CloudWatch logs.</p>"""
    schedule_type: NotRequired["capo_glue.types.schedule_type.ScheduleType"]
    """<p>The type of schedule for a column statistics task. Possible values may be <code>CRON</code> or <code>AUTO</code>.</p>"""
    setting_source: NotRequired["capo_glue.types.setting_source.SettingSource"]
    """<p>The source of setting the column statistics task. Possible values may be <code>CATALOG</code> or <code>TABLE</code>.</p>"""
    last_execution_attempt: NotRequired[
        "capo_glue.types.execution_attempt.ExecutionAttempt"
    ]
    """<p>The last <code>ExecutionAttempt</code> for the column statistics task run.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ColumnStatisticsTaskSettings:
    out: ColumnStatisticsTaskSettings = {}  # type: ignore[typeddict-item]
    if data.get("DatabaseName") is not None:
        out["database_name"] = data["DatabaseName"]
    if data.get("TableName") is not None:
        out["table_name"] = data["TableName"]
    if data.get("Schedule") is not None:
        import capo_glue.types.schedule

        out["schedule"] = capo_glue.types.schedule._deserialize_aws_json_1_1(
            data["Schedule"]
        )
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
    if data.get("ScheduleType") is not None:
        import capo_glue.types.schedule_type

        out["schedule_type"] = capo_glue.types.schedule_type._deserialize_aws_json_1_1(
            data["ScheduleType"]
        )
    if data.get("SettingSource") is not None:
        import capo_glue.types.setting_source

        out["setting_source"] = (
            capo_glue.types.setting_source._deserialize_aws_json_1_1(
                data["SettingSource"]
            )
        )
    if data.get("LastExecutionAttempt") is not None:
        import capo_glue.types.execution_attempt

        out["last_execution_attempt"] = (
            capo_glue.types.execution_attempt._deserialize_aws_json_1_1(
                data["LastExecutionAttempt"]
            )
        )
    return out
