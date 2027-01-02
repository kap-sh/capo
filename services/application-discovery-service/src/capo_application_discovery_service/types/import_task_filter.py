"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#ImportTaskFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_discovery_service.types.import_task_filter_name
    import capo_application_discovery_service.types.import_task_filter_value_list


class ImportTaskFilter(TypedDict, closed=True):
    name: NotRequired[
        "capo_application_discovery_service.types.import_task_filter_name.ImportTaskFilterName"
    ]
    """<p>The name, status, or import task ID for a specific import task.</p>"""
    values: NotRequired[
        "capo_application_discovery_service.types.import_task_filter_value_list.ImportTaskFilterValueList"
    ]
    """<p>An array of strings that you can provide to match against a specific name, status, or import task ID to filter the results for your import task queries.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ImportTaskFilter) -> dict:
    out: dict = {}
    if "name" in value:
        import capo_application_discovery_service.types.import_task_filter_name

        out["name"] = (
            capo_application_discovery_service.types.import_task_filter_name._serialize_aws_json_1_1(
                value["name"]
            )
        )
    if "values" in value:
        import capo_application_discovery_service.types.import_task_filter_value_list

        out["values"] = (
            capo_application_discovery_service.types.import_task_filter_value_list._serialize_aws_json_1_1(
                value["values"]
            )
        )
    return out
