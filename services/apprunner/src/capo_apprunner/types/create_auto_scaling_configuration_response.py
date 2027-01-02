"""Generated from Smithy shape ``com.amazonaws.apprunner#CreateAutoScalingConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_apprunner.errors import DeserializationError

if TYPE_CHECKING:
    import capo_apprunner.types.auto_scaling_configuration


class CreateAutoScalingConfigurationResponse(TypedDict, closed=True):
    auto_scaling_configuration: (
        "capo_apprunner.types.auto_scaling_configuration.AutoScalingConfiguration"
    )
    """<p>A description of the App Runner auto scaling configuration that's created by this request.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CreateAutoScalingConfigurationResponse:
    out: CreateAutoScalingConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("AutoScalingConfiguration") is not None:
        import capo_apprunner.types.auto_scaling_configuration

        out["auto_scaling_configuration"] = (
            capo_apprunner.types.auto_scaling_configuration._deserialize_aws_json_1_0(
                data["AutoScalingConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "CreateAutoScalingConfigurationResponse.auto_scaling_configuration required"
        )
    return out
