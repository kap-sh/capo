"""Generated from Smithy shape ``com.amazonaws.configservice#ConfigurationRecorderFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.configuration_recorder_filter_name
    import capo_config_service.types.configuration_recorder_filter_values


class ConfigurationRecorderFilter(TypedDict, closed=True):
    filter_name: NotRequired[
        "capo_config_service.types.configuration_recorder_filter_name.ConfigurationRecorderFilterName"
    ]
    """<p>The name of the type of filter. Currently, only <code>recordingScope</code> is supported.</p>"""
    filter_value: NotRequired[
        "capo_config_service.types.configuration_recorder_filter_values.ConfigurationRecorderFilterValues"
    ]
    """<p>The value of the filter. For <code>recordingScope</code>, valid values include: <code>INTERNAL</code> and <code>PAID</code>.</p> <p> <code>INTERNAL</code> indicates that the <a href="https://docs.aws.amazon.com/config/latest/APIReference/API_ConfigurationItem.html">ConfigurationItems</a> in scope for the configuration recorder are recorded for free.</p> <p> <code>PAID</code> indicates that the <a href="https://docs.aws.amazon.com/config/latest/APIReference/API_ConfigurationItem.html">ConfigurationItems</a> in scope for the configuration recorder impact the costs to your bill.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ConfigurationRecorderFilter) -> dict:
    out: dict = {}
    if "filter_name" in value:
        import capo_config_service.types.configuration_recorder_filter_name

        out["filterName"] = (
            capo_config_service.types.configuration_recorder_filter_name._serialize_aws_json_1_1(
                value["filter_name"]
            )
        )
    if "filter_value" in value:
        import capo_config_service.types.configuration_recorder_filter_values

        out["filterValue"] = (
            capo_config_service.types.configuration_recorder_filter_values._serialize_aws_json_1_1(
                value["filter_value"]
            )
        )
    return out
