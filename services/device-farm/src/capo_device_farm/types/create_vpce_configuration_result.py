"""Generated from Smithy shape ``com.amazonaws.devicefarm#CreateVPCEConfigurationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.vpce_configuration


class CreateVPCEConfigurationResult(TypedDict, closed=True):
    vpce_configuration: NotRequired[
        "capo_device_farm.types.vpce_configuration.VPCEConfiguration"
    ]
    """<p>An object that contains information about your VPC endpoint configuration.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateVPCEConfigurationResult:
    out: CreateVPCEConfigurationResult = {}  # type: ignore[typeddict-item]
    if data.get("vpceConfiguration") is not None:
        import capo_device_farm.types.vpce_configuration

        out["vpce_configuration"] = (
            capo_device_farm.types.vpce_configuration._deserialize_aws_json_1_1(
                data["vpceConfiguration"]
            )
        )
    return out
