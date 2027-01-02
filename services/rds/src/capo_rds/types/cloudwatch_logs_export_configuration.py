"""Generated from Smithy shape ``com.amazonaws.rds#CloudwatchLogsExportConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds.types.log_type_list


class CloudwatchLogsExportConfiguration(TypedDict, closed=True):
    enable_log_types: NotRequired["capo_rds.types.log_type_list.LogTypeList"]
    """<p>The list of log types to enable.</p> <p>The following values are valid for each DB engine:</p> <ul> <li> <p>Aurora MySQL - <code>audit | error | general | slowquery</code> </p> </li> <li> <p>Aurora PostgreSQL - <code>postgresql</code> </p> </li> <li> <p>RDS for MySQL - <code>error | general | slowquery</code> </p> </li> <li> <p>RDS for PostgreSQL - <code>postgresql | upgrade</code> </p> </li> </ul>"""
    disable_log_types: NotRequired["capo_rds.types.log_type_list.LogTypeList"]
    """<p>The list of log types to disable.</p> <p>The following values are valid for each DB engine:</p> <ul> <li> <p>Aurora MySQL - <code>audit | error | general | slowquery</code> </p> </li> <li> <p>Aurora PostgreSQL - <code>postgresql</code> </p> </li> <li> <p>RDS for MySQL - <code>error | general | slowquery</code> </p> </li> <li> <p>RDS for PostgreSQL - <code>postgresql | upgrade</code> </p> </li> </ul>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CloudwatchLogsExportConfiguration, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "enable_log_types" in value:
        import capo_rds.types.log_type_list

        capo_rds.types.log_type_list._serialize_query(
            value["enable_log_types"], pairs, f"{key_prefix}EnableLogTypes"
        )
    if "disable_log_types" in value:
        import capo_rds.types.log_type_list

        capo_rds.types.log_type_list._serialize_query(
            value["disable_log_types"], pairs, f"{key_prefix}DisableLogTypes"
        )
