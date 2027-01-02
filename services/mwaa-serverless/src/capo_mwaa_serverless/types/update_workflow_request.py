"""Generated from Smithy shape ``com.amazonaws.mwaaserverless#UpdateWorkflowRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mwaa_serverless.types.code
    import capo_mwaa_serverless.types.definition_s3_location
    import capo_mwaa_serverless.types.description_string
    import capo_mwaa_serverless.types.engine_version
    import capo_mwaa_serverless.types.environment
    import capo_mwaa_serverless.types.generic_string
    import capo_mwaa_serverless.types.logging_configuration
    import capo_mwaa_serverless.types.network_configuration
    import capo_mwaa_serverless.types.on_behalf_of_identity
    import capo_mwaa_serverless.types.role_arn
    import capo_mwaa_serverless.types.workflow_arn


class UpdateWorkflowRequest(TypedDict, closed=True):
    workflow_arn: "capo_mwaa_serverless.types.workflow_arn.WorkflowArn"
    """<p>The Amazon Resource Name (ARN) of the workflow you want to update.</p>"""
    definition_s3_location: (
        "capo_mwaa_serverless.types.definition_s3_location.DefinitionS3Location"
    )
    """<p>The Amazon S3 location where the updated workflow definition file is stored.</p>"""
    code: NotRequired["capo_mwaa_serverless.types.code.Code"]
    """<p>The location of code artifacts in Amazon S3 for the updated workflow. The service copies the code from this location at the time of the request.</p>"""
    role_arn: "capo_mwaa_serverless.types.role_arn.RoleARN"
    """<p>The Amazon Resource Name (ARN) of the IAM role that Amazon Managed Workflows for Apache Airflow Serverless assumes when it executes the updated workflow.</p>"""
    description: NotRequired[
        "capo_mwaa_serverless.types.description_string.DescriptionString"
    ]
    """<p>An updated description for the workflow.</p>"""
    logging_configuration: NotRequired[
        "capo_mwaa_serverless.types.logging_configuration.LoggingConfiguration"
    ]
    """<p>Updated logging configuration for the workflow.</p>"""
    engine_version: NotRequired[
        "capo_mwaa_serverless.types.engine_version.EngineVersion"
    ]
    """<p>The version of the Amazon Managed Workflows for Apache Airflow Serverless engine that you want to use for the updated workflow.</p>"""
    network_configuration: NotRequired[
        "capo_mwaa_serverless.types.network_configuration.NetworkConfiguration"
    ]
    """<p>Updated network configuration for the workflow execution environment.</p>"""
    environment: NotRequired["capo_mwaa_serverless.types.environment.Environment"]
    """<p>The environment variables to set for tasks in the workflow.</p> <important> <p>The variables that you specify replace all existing environment variables for the workflow. If you don't specify this parameter, the workflow has no environment variables. To keep existing environment variables, include them in the request.</p> </important>"""
    trigger_mode: NotRequired["capo_mwaa_serverless.types.generic_string.GenericString"]
    """<p>The trigger mode for the workflow execution.</p>"""
    on_behalf_of: NotRequired[
        "capo_mwaa_serverless.types.on_behalf_of_identity.OnBehalfOfIdentity"
    ]
    """<p>Specifies whether scheduled runs of the new workflow version carry your identity context in addition to the execution role. Identity context is information about your user identity that Amazon Web Services propagates with your credentials, for example when you sign in through IAM Identity Center. Specify one of the following values:</p> <ul> <li> <p> <code>EXECUTION_ROLE</code> – If you specify this value, scheduled runs use only the execution role that you specify in <code>RoleArn</code>.</p> </li> <li> <p> <code>ORIGIN_IDENTITY</code> – If you specify this value, scheduled runs use the execution role that you specify in <code>RoleArn</code>, with your identity context attached. To use this value, the workflow definition must include a schedule. The credentials that you sign the request with must also include identity context.</p> </li> </ul> <important> <p>If you don't specify this parameter, the new workflow version uses <code>EXECUTION_ROLE</code>, and its scheduled runs no longer carry your identity context. To keep your identity context attached to scheduled runs, specify <code>ORIGIN_IDENTITY</code> again. Scheduled runs of the new version then carry the identity context from your update request.</p> </important>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UpdateWorkflowRequest) -> dict:
    out: dict = {}
    out["WorkflowArn"] = value["workflow_arn"]
    import capo_mwaa_serverless.types.definition_s3_location

    out["DefinitionS3Location"] = (
        capo_mwaa_serverless.types.definition_s3_location._serialize_aws_json_1_0(
            value["definition_s3_location"]
        )
    )
    if "code" in value:
        import capo_mwaa_serverless.types.code

        out["Code"] = capo_mwaa_serverless.types.code._serialize_aws_json_1_0(
            value["code"]
        )
    out["RoleArn"] = value["role_arn"]
    if "description" in value:
        out["Description"] = value["description"]
    if "logging_configuration" in value:
        import capo_mwaa_serverless.types.logging_configuration

        out["LoggingConfiguration"] = (
            capo_mwaa_serverless.types.logging_configuration._serialize_aws_json_1_0(
                value["logging_configuration"]
            )
        )
    if "engine_version" in value:
        import capo_mwaa_serverless.types.engine_version

        out["EngineVersion"] = (
            capo_mwaa_serverless.types.engine_version._serialize_aws_json_1_0(
                value["engine_version"]
            )
        )
    if "network_configuration" in value:
        import capo_mwaa_serverless.types.network_configuration

        out["NetworkConfiguration"] = (
            capo_mwaa_serverless.types.network_configuration._serialize_aws_json_1_0(
                value["network_configuration"]
            )
        )
    if "environment" in value:
        import capo_mwaa_serverless.types.environment

        out["Environment"] = (
            capo_mwaa_serverless.types.environment._serialize_aws_json_1_0(
                value["environment"]
            )
        )
    if "trigger_mode" in value:
        out["TriggerMode"] = value["trigger_mode"]
    if "on_behalf_of" in value:
        import capo_mwaa_serverless.types.on_behalf_of_identity

        out["OnBehalfOf"] = (
            capo_mwaa_serverless.types.on_behalf_of_identity._serialize_aws_json_1_0(
                value["on_behalf_of"]
            )
        )
    return out


def _redact_sensitive(value: UpdateWorkflowRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "environment" in value:
        import capo_mwaa_serverless.types.environment

        out["environment"] = capo_mwaa_serverless.types.environment._redact_sensitive(
            value["environment"]
        )
    return out
