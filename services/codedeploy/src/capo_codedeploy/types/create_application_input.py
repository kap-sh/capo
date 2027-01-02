"""Generated from Smithy shape ``com.amazonaws.codedeploy#CreateApplicationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codedeploy.types.application_name
    import capo_codedeploy.types.compute_platform
    import capo_codedeploy.types.tag_list


class CreateApplicationInput(TypedDict, closed=True):
    application_name: "capo_codedeploy.types.application_name.ApplicationName"
    """<p>The name of the application. This name must be unique with the applicable user or Amazon Web Services account.</p>"""
    compute_platform: NotRequired[
        "capo_codedeploy.types.compute_platform.ComputePlatform"
    ]
    """<p> The destination platform type for the deployment (<code>Lambda</code>, <code>Server</code>, or <code>ECS</code>).</p>"""
    tags: NotRequired["capo_codedeploy.types.tag_list.TagList"]
    """<p> The metadata that you apply to CodeDeploy applications to help you organize and categorize them. Each tag consists of a key and an optional value, both of which you define. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateApplicationInput) -> dict:
    out: dict = {}
    out["applicationName"] = value["application_name"]
    if "compute_platform" in value:
        import capo_codedeploy.types.compute_platform

        out["computePlatform"] = (
            capo_codedeploy.types.compute_platform._serialize_aws_json_1_1(
                value["compute_platform"]
            )
        )
    if "tags" in value:
        import capo_codedeploy.types.tag_list

        out["tags"] = capo_codedeploy.types.tag_list._serialize_aws_json_1_1(
            value["tags"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateApplicationInput) -> dict:
    out: dict = {}
    out["applicationName"] = value["application_name"]
    if "compute_platform" in value:
        import capo_codedeploy.types.compute_platform

        out["computePlatform"] = capo_codedeploy.types.compute_platform._serialize_cbor(
            value["compute_platform"]
        )
    if "tags" in value:
        import capo_codedeploy.types.tag_list

        out["tags"] = capo_codedeploy.types.tag_list._serialize_cbor(value["tags"])
    return out
