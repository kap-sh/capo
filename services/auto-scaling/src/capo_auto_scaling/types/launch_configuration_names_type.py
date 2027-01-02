"""Generated from Smithy shape ``com.amazonaws.autoscaling#LaunchConfigurationNamesType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auto_scaling.types.launch_configuration_names
    import capo_auto_scaling.types.max_records
    import capo_auto_scaling.types.xml_string


class LaunchConfigurationNamesType(TypedDict, closed=True):
    launch_configuration_names: NotRequired[
        "capo_auto_scaling.types.launch_configuration_names.LaunchConfigurationNames"
    ]
    """<p>The launch configuration names. If you omit this property, all launch configurations are described.</p> <p>Array Members: Maximum number of 50 items.</p>"""
    next_token: NotRequired["capo_auto_scaling.types.xml_string.XmlString"]
    """<p>The token for the next set of items to return. (You received this token from a previous call.)</p>"""
    max_records: NotRequired["capo_auto_scaling.types.max_records.MaxRecords"]
    """<p>The maximum number of items to return with this call. The default value is <code>50</code> and the maximum value is <code>100</code>.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: LaunchConfigurationNamesType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "launch_configuration_names" in value:
        import capo_auto_scaling.types.launch_configuration_names

        capo_auto_scaling.types.launch_configuration_names._serialize_query(
            value["launch_configuration_names"],
            pairs,
            f"{key_prefix}LaunchConfigurationNames",
        )
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
    if "max_records" in value:
        pairs.append((f"{key_prefix}MaxRecords", str(value["max_records"])))
