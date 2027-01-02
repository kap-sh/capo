"""Generated from Smithy shape ``com.amazonaws.configservice#DescribeConfigurationRecordersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.configuration_recorder_list


class DescribeConfigurationRecordersResponse(TypedDict, closed=True):
    configuration_recorders: NotRequired[
        "capo_config_service.types.configuration_recorder_list.ConfigurationRecorderList"
    ]
    """<p>A list that contains the descriptions of the specified configuration recorders.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeConfigurationRecordersResponse:
    out: DescribeConfigurationRecordersResponse = {}  # type: ignore[typeddict-item]
    if data.get("ConfigurationRecorders") is not None:
        import capo_config_service.types.configuration_recorder_list

        out["configuration_recorders"] = (
            capo_config_service.types.configuration_recorder_list._deserialize_aws_json_1_1(
                data["ConfigurationRecorders"]
            )
        )
    return out
