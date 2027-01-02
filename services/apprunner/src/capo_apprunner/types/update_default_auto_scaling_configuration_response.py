"""Generated from Smithy shape ``com.amazonaws.apprunner#UpdateDefaultAutoScalingConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_apprunner.errors import DeserializationError

if TYPE_CHECKING:
    import capo_apprunner.types.auto_scaling_configuration


class UpdateDefaultAutoScalingConfigurationResponse(TypedDict, closed=True):
    auto_scaling_configuration: (
        "capo_apprunner.types.auto_scaling_configuration.AutoScalingConfiguration"
    )
    """<p>A description of the App Runner auto scaling configuration that was set as default.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(
    data: dict,
) -> UpdateDefaultAutoScalingConfigurationResponse:
    out: UpdateDefaultAutoScalingConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("AutoScalingConfiguration") is not None:
        import capo_apprunner.types.auto_scaling_configuration

        out["auto_scaling_configuration"] = (
            capo_apprunner.types.auto_scaling_configuration._deserialize_aws_json_1_0(
                data["AutoScalingConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateDefaultAutoScalingConfigurationResponse.auto_scaling_configuration required"
        )
    return out
