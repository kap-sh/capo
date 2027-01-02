"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#SystemInstanceFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.system_instance_filter_name
    import capo_iotthingsgraph.types.system_instance_filter_values


class SystemInstanceFilter(TypedDict, closed=True):
    name: NotRequired[
        "capo_iotthingsgraph.types.system_instance_filter_name.SystemInstanceFilterName"
    ]
    """<p>The name of the search filter field.</p>"""
    value: NotRequired[
        "capo_iotthingsgraph.types.system_instance_filter_values.SystemInstanceFilterValues"
    ]
    """<p>An array of string values for the search filter field. Multiple values function as AND criteria in the search. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SystemInstanceFilter) -> dict:
    out: dict = {}
    if "name" in value:
        import capo_iotthingsgraph.types.system_instance_filter_name

        out["name"] = (
            capo_iotthingsgraph.types.system_instance_filter_name._serialize_aws_json_1_1(
                value["name"]
            )
        )
    if "value" in value:
        import capo_iotthingsgraph.types.system_instance_filter_values

        out["value"] = (
            capo_iotthingsgraph.types.system_instance_filter_values._serialize_aws_json_1_1(
                value["value"]
            )
        )
    return out
