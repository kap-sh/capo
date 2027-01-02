"""Generated from Smithy shape ``com.amazonaws.codepipeline#ActionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codepipeline.types.action_configuration_map


class ActionConfiguration(TypedDict, closed=True):
    configuration: NotRequired[
        "capo_codepipeline.types.action_configuration_map.ActionConfigurationMap"
    ]
    """<p>The configuration data for the action.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ActionConfiguration:
    out: ActionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("configuration") is not None:
        import capo_codepipeline.types.action_configuration_map

        out["configuration"] = (
            capo_codepipeline.types.action_configuration_map._deserialize_aws_json_1_1(
                data["configuration"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ActionConfiguration:
    out: ActionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("configuration") is not None:
        import capo_codepipeline.types.action_configuration_map

        out["configuration"] = (
            capo_codepipeline.types.action_configuration_map._deserialize_cbor(
                data["configuration"]
            )
        )
    return out
