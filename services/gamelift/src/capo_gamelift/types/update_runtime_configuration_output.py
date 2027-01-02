"""Generated from Smithy shape ``com.amazonaws.gamelift#UpdateRuntimeConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_gamelift.types.runtime_configuration


class UpdateRuntimeConfigurationOutput(TypedDict, closed=True):
    runtime_configuration: NotRequired[
        "capo_gamelift.types.runtime_configuration.RuntimeConfiguration"
    ]
    """<p>The runtime configuration currently in use by computes in the fleet. If the update is successful, all property changes are shown. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateRuntimeConfigurationOutput:
    out: UpdateRuntimeConfigurationOutput = {}  # type: ignore[typeddict-item]
    if data.get("RuntimeConfiguration") is not None:
        import capo_gamelift.types.runtime_configuration

        out["runtime_configuration"] = (
            capo_gamelift.types.runtime_configuration._deserialize_aws_json_1_1(
                data["RuntimeConfiguration"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> UpdateRuntimeConfigurationOutput:
    out: UpdateRuntimeConfigurationOutput = {}  # type: ignore[typeddict-item]
    if data.get("RuntimeConfiguration") is not None:
        import capo_gamelift.types.runtime_configuration

        out["runtime_configuration"] = (
            capo_gamelift.types.runtime_configuration._deserialize_cbor(
                data["RuntimeConfiguration"]
            )
        )
    return out
