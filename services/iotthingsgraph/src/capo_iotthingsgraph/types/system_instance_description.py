"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#SystemInstanceDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.definition_document
    import capo_iotthingsgraph.types.dependency_revisions
    import capo_iotthingsgraph.types.metrics_configuration
    import capo_iotthingsgraph.types.role_arn
    import capo_iotthingsgraph.types.s3_bucket_name
    import capo_iotthingsgraph.types.system_instance_summary
    import capo_iotthingsgraph.types.version


class SystemInstanceDescription(TypedDict, closed=True):
    summary: NotRequired[
        "capo_iotthingsgraph.types.system_instance_summary.SystemInstanceSummary"
    ]
    """<p>An object that contains summary information about a system instance.</p>"""
    definition: NotRequired[
        "capo_iotthingsgraph.types.definition_document.DefinitionDocument"
    ]
    s3_bucket_name: NotRequired["capo_iotthingsgraph.types.s3_bucket_name.S3BucketName"]
    """<p>The Amazon Simple Storage Service bucket where information about a system instance is stored.</p>"""
    metrics_configuration: NotRequired[
        "capo_iotthingsgraph.types.metrics_configuration.MetricsConfiguration"
    ]
    validated_namespace_version: NotRequired[
        "capo_iotthingsgraph.types.version.Version"
    ]
    """<p>The version of the user's namespace against which the system instance was validated.</p>"""
    validated_dependency_revisions: NotRequired[
        "capo_iotthingsgraph.types.dependency_revisions.DependencyRevisions"
    ]
    """<p>A list of objects that contain all of the IDs and revision numbers of workflows and systems that are used in a system instance.</p>"""
    flow_actions_role_arn: NotRequired["capo_iotthingsgraph.types.role_arn.RoleArn"]
    """<p>The AWS Identity and Access Management (IAM) role that AWS IoT Things Graph assumes during flow execution in a cloud deployment. This role must have read and write permissionss to AWS Lambda and AWS IoT and to any other AWS services that the flow uses.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SystemInstanceDescription:
    out: SystemInstanceDescription = {}  # type: ignore[typeddict-item]
    if data.get("summary") is not None:
        import capo_iotthingsgraph.types.system_instance_summary

        out["summary"] = (
            capo_iotthingsgraph.types.system_instance_summary._deserialize_aws_json_1_1(
                data["summary"]
            )
        )
    if data.get("definition") is not None:
        import capo_iotthingsgraph.types.definition_document

        out["definition"] = (
            capo_iotthingsgraph.types.definition_document._deserialize_aws_json_1_1(
                data["definition"]
            )
        )
    if data.get("s3BucketName") is not None:
        out["s3_bucket_name"] = data["s3BucketName"]
    if data.get("metricsConfiguration") is not None:
        import capo_iotthingsgraph.types.metrics_configuration

        out["metrics_configuration"] = (
            capo_iotthingsgraph.types.metrics_configuration._deserialize_aws_json_1_1(
                data["metricsConfiguration"]
            )
        )
    if data.get("validatedNamespaceVersion") is not None:
        out["validated_namespace_version"] = data["validatedNamespaceVersion"]
    if data.get("validatedDependencyRevisions") is not None:
        import capo_iotthingsgraph.types.dependency_revisions

        out["validated_dependency_revisions"] = (
            capo_iotthingsgraph.types.dependency_revisions._deserialize_aws_json_1_1(
                data["validatedDependencyRevisions"]
            )
        )
    if data.get("flowActionsRoleArn") is not None:
        out["flow_actions_role_arn"] = data["flowActionsRoleArn"]
    return out
