"""Generated from Smithy shape ``com.amazonaws.configservice#DescribeConfigurationRecorderStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.configuration_recorder_status_list


class DescribeConfigurationRecorderStatusResponse(TypedDict, closed=True):
    configuration_recorders_status: NotRequired[
        "capo_config_service.types.configuration_recorder_status_list.ConfigurationRecorderStatusList"
    ]
    """<p>A list that contains status of the specified recorders.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> DescribeConfigurationRecorderStatusResponse:
    out: DescribeConfigurationRecorderStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("ConfigurationRecordersStatus") is not None:
        import capo_config_service.types.configuration_recorder_status_list

        out["configuration_recorders_status"] = (
            capo_config_service.types.configuration_recorder_status_list._deserialize_aws_json_1_1(
                data["ConfigurationRecordersStatus"]
            )
        )
    return out
