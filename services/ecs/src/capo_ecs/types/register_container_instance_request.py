"""Generated from Smithy shape ``com.amazonaws.ecs#RegisterContainerInstanceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.attributes
    import capo_ecs.types.platform_devices
    import capo_ecs.types.resources
    import capo_ecs.types.string
    import capo_ecs.types.tags
    import capo_ecs.types.version_info


class RegisterContainerInstanceRequest(TypedDict, closed=True):
    cluster: NotRequired["capo_ecs.types.string.String"]
    """<p>The short name or full Amazon Resource Name (ARN) of the cluster to register your container instance with. If you do not specify a cluster, the default cluster is assumed.</p>"""
    instance_identity_document: NotRequired["capo_ecs.types.string.String"]
    """<p>The instance identity document for the EC2 instance to register. This document can be found by running the following command from the instance: <code>curl http://169.254.169.254/latest/dynamic/instance-identity/document/</code> </p>"""
    instance_identity_document_signature: NotRequired["capo_ecs.types.string.String"]
    """<p>The instance identity document signature for the EC2 instance to register. This signature can be found by running the following command from the instance: <code>curl http://169.254.169.254/latest/dynamic/instance-identity/signature/</code> </p>"""
    total_resources: NotRequired["capo_ecs.types.resources.Resources"]
    """<p>The resources available on the instance.</p>"""
    version_info: NotRequired["capo_ecs.types.version_info.VersionInfo"]
    """<p>The version information for the Amazon ECS container agent and Docker daemon that runs on the container instance.</p>"""
    container_instance_arn: NotRequired["capo_ecs.types.string.String"]
    """<p>The ARN of the container instance (if it was previously registered).</p>"""
    attributes: NotRequired["capo_ecs.types.attributes.Attributes"]
    """<p>The container instance attributes that this container instance supports.</p>"""
    platform_devices: NotRequired["capo_ecs.types.platform_devices.PlatformDevices"]
    """<p>The devices that are available on the container instance. The supported device types are GPUs and Neuron devices.</p>"""
    tags: NotRequired["capo_ecs.types.tags.Tags"]
    """<p>The metadata that you apply to the container instance to help you categorize and organize them. Each tag consists of a key and an optional value. You define both.</p> <p>The following basic restrictions apply to tags:</p> <ul> <li> <p>Maximum number of tags per resource - 50</p> </li> <li> <p>For each resource, each tag key must be unique, and each tag key can have only one value.</p> </li> <li> <p>Maximum key length - 128 Unicode characters in UTF-8</p> </li> <li> <p>Maximum value length - 256 Unicode characters in UTF-8</p> </li> <li> <p>If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . _ : / @.</p> </li> <li> <p>Tag keys and values are case-sensitive.</p> </li> <li> <p>Do not use <code>aws:</code>, <code>AWS:</code>, or any upper or lowercase combination of such as a prefix for either keys or values as it is reserved for Amazon Web Services use. You cannot edit or delete tag keys or values with this prefix. Tags with this prefix do not count against your tags per resource limit.</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RegisterContainerInstanceRequest) -> dict:
    out: dict = {}
    if "cluster" in value:
        out["cluster"] = value["cluster"]
    if "instance_identity_document" in value:
        out["instanceIdentityDocument"] = value["instance_identity_document"]
    if "instance_identity_document_signature" in value:
        out["instanceIdentityDocumentSignature"] = value[
            "instance_identity_document_signature"
        ]
    if "total_resources" in value:
        import capo_ecs.types.resources

        out["totalResources"] = capo_ecs.types.resources._serialize_aws_json_1_1(
            value["total_resources"]
        )
    if "version_info" in value:
        import capo_ecs.types.version_info

        out["versionInfo"] = capo_ecs.types.version_info._serialize_aws_json_1_1(
            value["version_info"]
        )
    if "container_instance_arn" in value:
        out["containerInstanceArn"] = value["container_instance_arn"]
    if "attributes" in value:
        import capo_ecs.types.attributes

        out["attributes"] = capo_ecs.types.attributes._serialize_aws_json_1_1(
            value["attributes"]
        )
    if "platform_devices" in value:
        import capo_ecs.types.platform_devices

        out["platformDevices"] = (
            capo_ecs.types.platform_devices._serialize_aws_json_1_1(
                value["platform_devices"]
            )
        )
    if "tags" in value:
        import capo_ecs.types.tags

        out["tags"] = capo_ecs.types.tags._serialize_aws_json_1_1(value["tags"])
    return out
