"""Generated from Smithy shape ``com.amazonaws.neptune#CloudwatchLogsExportConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptune.types.log_type_list


class CloudwatchLogsExportConfiguration(TypedDict, closed=True):
    enable_log_types: NotRequired["capo_neptune.types.log_type_list.LogTypeList"]
    """<p>The list of log types to enable.</p>"""
    disable_log_types: NotRequired["capo_neptune.types.log_type_list.LogTypeList"]
    """<p>The list of log types to disable.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CloudwatchLogsExportConfiguration, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "enable_log_types" in value:
        import capo_neptune.types.log_type_list

        capo_neptune.types.log_type_list._serialize_query(
            value["enable_log_types"], pairs, f"{key_prefix}EnableLogTypes"
        )
    if "disable_log_types" in value:
        import capo_neptune.types.log_type_list

        capo_neptune.types.log_type_list._serialize_query(
            value["disable_log_types"], pairs, f"{key_prefix}DisableLogTypes"
        )
