"""Generated from Smithy shape ``com.amazonaws.codepipeline#CreateCustomActionTypeInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codepipeline.types.action_category
    import capo_codepipeline.types.action_configuration_property_list
    import capo_codepipeline.types.action_provider
    import capo_codepipeline.types.action_type_settings
    import capo_codepipeline.types.artifact_details
    import capo_codepipeline.types.tag_list
    import capo_codepipeline.types.version


class CreateCustomActionTypeInput(TypedDict, closed=True):
    category: "capo_codepipeline.types.action_category.ActionCategory"
    """<p>The category of the custom action, such as a build action or a test action.</p>"""
    provider: "capo_codepipeline.types.action_provider.ActionProvider"
    """<p>The provider of the service used in the custom action, such as CodeDeploy.</p>"""
    version: "capo_codepipeline.types.version.Version"
    """<p>The version identifier of the custom action.</p>"""
    settings: NotRequired[
        "capo_codepipeline.types.action_type_settings.ActionTypeSettings"
    ]
    """<p>URLs that provide users information about this custom action.</p>"""
    configuration_properties: NotRequired[
        "capo_codepipeline.types.action_configuration_property_list.ActionConfigurationPropertyList"
    ]
    """<p>The configuration properties for the custom action.</p> <note> <p>You can refer to a name in the configuration properties of the custom action within the URL templates by following the format of {Config:name}, as long as the configuration property is both required and not secret. For more information, see <a href="https://docs.aws.amazon.com/codepipeline/latest/userguide/how-to-create-custom-action.html">Create a Custom Action for a Pipeline</a>.</p> </note>"""
    input_artifact_details: "capo_codepipeline.types.artifact_details.ArtifactDetails"
    """<p>The details of the input artifact for the action, such as its commit ID.</p>"""
    output_artifact_details: "capo_codepipeline.types.artifact_details.ArtifactDetails"
    """<p>The details of the output artifact of the action, such as its commit ID.</p>"""
    tags: NotRequired["capo_codepipeline.types.tag_list.TagList"]
    """<p>The tags for the custom action.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateCustomActionTypeInput) -> dict:
    out: dict = {}
    import capo_codepipeline.types.action_category

    out["category"] = capo_codepipeline.types.action_category._serialize_aws_json_1_1(
        value["category"]
    )
    out["provider"] = value["provider"]
    out["version"] = value["version"]
    if "settings" in value:
        import capo_codepipeline.types.action_type_settings

        out["settings"] = (
            capo_codepipeline.types.action_type_settings._serialize_aws_json_1_1(
                value["settings"]
            )
        )
    if "configuration_properties" in value:
        import capo_codepipeline.types.action_configuration_property_list

        out["configurationProperties"] = (
            capo_codepipeline.types.action_configuration_property_list._serialize_aws_json_1_1(
                value["configuration_properties"]
            )
        )
    import capo_codepipeline.types.artifact_details

    out["inputArtifactDetails"] = (
        capo_codepipeline.types.artifact_details._serialize_aws_json_1_1(
            value["input_artifact_details"]
        )
    )
    import capo_codepipeline.types.artifact_details

    out["outputArtifactDetails"] = (
        capo_codepipeline.types.artifact_details._serialize_aws_json_1_1(
            value["output_artifact_details"]
        )
    )
    if "tags" in value:
        import capo_codepipeline.types.tag_list

        out["tags"] = capo_codepipeline.types.tag_list._serialize_aws_json_1_1(
            value["tags"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateCustomActionTypeInput) -> dict:
    out: dict = {}
    import capo_codepipeline.types.action_category

    out["category"] = capo_codepipeline.types.action_category._serialize_cbor(
        value["category"]
    )
    out["provider"] = value["provider"]
    out["version"] = value["version"]
    if "settings" in value:
        import capo_codepipeline.types.action_type_settings

        out["settings"] = capo_codepipeline.types.action_type_settings._serialize_cbor(
            value["settings"]
        )
    if "configuration_properties" in value:
        import capo_codepipeline.types.action_configuration_property_list

        out["configurationProperties"] = (
            capo_codepipeline.types.action_configuration_property_list._serialize_cbor(
                value["configuration_properties"]
            )
        )
    import capo_codepipeline.types.artifact_details

    out["inputArtifactDetails"] = (
        capo_codepipeline.types.artifact_details._serialize_cbor(
            value["input_artifact_details"]
        )
    )
    import capo_codepipeline.types.artifact_details

    out["outputArtifactDetails"] = (
        capo_codepipeline.types.artifact_details._serialize_cbor(
            value["output_artifact_details"]
        )
    )
    if "tags" in value:
        import capo_codepipeline.types.tag_list

        out["tags"] = capo_codepipeline.types.tag_list._serialize_cbor(value["tags"])
    return out
