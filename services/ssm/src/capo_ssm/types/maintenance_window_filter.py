"""Generated from Smithy shape ``com.amazonaws.ssm#MaintenanceWindowFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.maintenance_window_filter_key
    import capo_ssm.types.maintenance_window_filter_values


class MaintenanceWindowFilter(TypedDict, closed=True):
    key: NotRequired[
        "capo_ssm.types.maintenance_window_filter_key.MaintenanceWindowFilterKey"
    ]
    """<p>The name of the filter.</p>"""
    values: NotRequired[
        "capo_ssm.types.maintenance_window_filter_values.MaintenanceWindowFilterValues"
    ]
    """<p>The filter values.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MaintenanceWindowFilter) -> dict:
    out: dict = {}
    if "key" in value:
        out["Key"] = value["key"]
    if "values" in value:
        import capo_ssm.types.maintenance_window_filter_values

        out["Values"] = (
            capo_ssm.types.maintenance_window_filter_values._serialize_aws_json_1_1(
                value["values"]
            )
        )
    return out
