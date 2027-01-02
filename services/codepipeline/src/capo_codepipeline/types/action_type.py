"""Generated from Smithy shape ``com.amazonaws.codepipeline#ActionType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_codepipeline.errors import DeserializationError

if TYPE_CHECKING:
    import capo_codepipeline.types.action_configuration_property_list
    import capo_codepipeline.types.action_type_id
    import capo_codepipeline.types.action_type_settings
    import capo_codepipeline.types.artifact_details


class ActionType(TypedDict, closed=True):
    id: "capo_codepipeline.types.action_type_id.ActionTypeId"
    """<p>Represents information about an action type.</p>"""
    settings: NotRequired[
        "capo_codepipeline.types.action_type_settings.ActionTypeSettings"
    ]
    """<p>The settings for the action type.</p>"""
    action_configuration_properties: NotRequired[
        "capo_codepipeline.types.action_configuration_property_list.ActionConfigurationPropertyList"
    ]
    """<p>The configuration properties for the action type.</p>"""
    input_artifact_details: "capo_codepipeline.types.artifact_details.ArtifactDetails"
    """<p>The details of the input artifact for the action, such as its commit ID.</p>"""
    output_artifact_details: "capo_codepipeline.types.artifact_details.ArtifactDetails"
    """<p>The details of the output artifact of the action, such as its commit ID.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ActionType:
    out: ActionType = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        import capo_codepipeline.types.action_type_id

        out["id"] = capo_codepipeline.types.action_type_id._deserialize_aws_json_1_1(
            data["id"]
        )
    else:
        raise DeserializationError("ActionType.id required")
    if data.get("settings") is not None:
        import capo_codepipeline.types.action_type_settings

        out["settings"] = (
            capo_codepipeline.types.action_type_settings._deserialize_aws_json_1_1(
                data["settings"]
            )
        )
    if data.get("actionConfigurationProperties") is not None:
        import capo_codepipeline.types.action_configuration_property_list

        out["action_configuration_properties"] = (
            capo_codepipeline.types.action_configuration_property_list._deserialize_aws_json_1_1(
                data["actionConfigurationProperties"]
            )
        )
    if data.get("inputArtifactDetails") is not None:
        import capo_codepipeline.types.artifact_details

        out["input_artifact_details"] = (
            capo_codepipeline.types.artifact_details._deserialize_aws_json_1_1(
                data["inputArtifactDetails"]
            )
        )
    else:
        raise DeserializationError("ActionType.input_artifact_details required")
    if data.get("outputArtifactDetails") is not None:
        import capo_codepipeline.types.artifact_details

        out["output_artifact_details"] = (
            capo_codepipeline.types.artifact_details._deserialize_aws_json_1_1(
                data["outputArtifactDetails"]
            )
        )
    else:
        raise DeserializationError("ActionType.output_artifact_details required")
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ActionType:
    out: ActionType = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        import capo_codepipeline.types.action_type_id

        out["id"] = capo_codepipeline.types.action_type_id._deserialize_cbor(data["id"])
    else:
        raise DeserializationError("ActionType.id required")
    if data.get("settings") is not None:
        import capo_codepipeline.types.action_type_settings

        out["settings"] = (
            capo_codepipeline.types.action_type_settings._deserialize_cbor(
                data["settings"]
            )
        )
    if data.get("actionConfigurationProperties") is not None:
        import capo_codepipeline.types.action_configuration_property_list

        out["action_configuration_properties"] = (
            capo_codepipeline.types.action_configuration_property_list._deserialize_cbor(
                data["actionConfigurationProperties"]
            )
        )
    if data.get("inputArtifactDetails") is not None:
        import capo_codepipeline.types.artifact_details

        out["input_artifact_details"] = (
            capo_codepipeline.types.artifact_details._deserialize_cbor(
                data["inputArtifactDetails"]
            )
        )
    else:
        raise DeserializationError("ActionType.input_artifact_details required")
    if data.get("outputArtifactDetails") is not None:
        import capo_codepipeline.types.artifact_details

        out["output_artifact_details"] = (
            capo_codepipeline.types.artifact_details._deserialize_cbor(
                data["outputArtifactDetails"]
            )
        )
    else:
        raise DeserializationError("ActionType.output_artifact_details required")
    return out
