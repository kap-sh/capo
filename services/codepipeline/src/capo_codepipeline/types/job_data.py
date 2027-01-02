"""Generated from Smithy shape ``com.amazonaws.codepipeline#JobData``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codepipeline.types.action_configuration
    import capo_codepipeline.types.action_type_id
    import capo_codepipeline.types.artifact_list
    import capo_codepipeline.types.aws_session_credentials
    import capo_codepipeline.types.continuation_token
    import capo_codepipeline.types.encryption_key
    import capo_codepipeline.types.pipeline_context


class JobData(TypedDict, closed=True):
    action_type_id: NotRequired["capo_codepipeline.types.action_type_id.ActionTypeId"]
    """<p>Represents information about an action type.</p>"""
    action_configuration: NotRequired[
        "capo_codepipeline.types.action_configuration.ActionConfiguration"
    ]
    """<p>Represents information about an action configuration.</p>"""
    pipeline_context: NotRequired[
        "capo_codepipeline.types.pipeline_context.PipelineContext"
    ]
    """<p>Represents information about a pipeline to a job worker.</p> <note> <p>Includes <code>pipelineArn</code> and <code>pipelineExecutionId</code> for custom jobs.</p> </note>"""
    input_artifacts: NotRequired["capo_codepipeline.types.artifact_list.ArtifactList"]
    """<p>The artifact supplied to the job.</p>"""
    output_artifacts: NotRequired["capo_codepipeline.types.artifact_list.ArtifactList"]
    """<p>The output of the job.</p>"""
    artifact_credentials: NotRequired[
        "capo_codepipeline.types.aws_session_credentials.AWSSessionCredentials"
    ]
    """<p>Represents an Amazon Web Services session credentials object. These credentials are temporary credentials that are issued by Amazon Web Services Secure Token Service (STS). They can be used to access input and output artifacts in the S3 bucket used to store artifacts for the pipeline in CodePipeline.</p>"""
    continuation_token: NotRequired[
        "capo_codepipeline.types.continuation_token.ContinuationToken"
    ]
    """<p>A system-generated token, such as a deployment ID, required by a job to continue the job asynchronously.</p>"""
    encryption_key: NotRequired["capo_codepipeline.types.encryption_key.EncryptionKey"]
    """<p>Represents information about the key used to encrypt data in the artifact store, such as an KMS key. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> JobData:
    out: JobData = {}  # type: ignore[typeddict-item]
    if data.get("actionTypeId") is not None:
        import capo_codepipeline.types.action_type_id

        out["action_type_id"] = (
            capo_codepipeline.types.action_type_id._deserialize_aws_json_1_1(
                data["actionTypeId"]
            )
        )
    if data.get("actionConfiguration") is not None:
        import capo_codepipeline.types.action_configuration

        out["action_configuration"] = (
            capo_codepipeline.types.action_configuration._deserialize_aws_json_1_1(
                data["actionConfiguration"]
            )
        )
    if data.get("pipelineContext") is not None:
        import capo_codepipeline.types.pipeline_context

        out["pipeline_context"] = (
            capo_codepipeline.types.pipeline_context._deserialize_aws_json_1_1(
                data["pipelineContext"]
            )
        )
    if data.get("inputArtifacts") is not None:
        import capo_codepipeline.types.artifact_list

        out["input_artifacts"] = (
            capo_codepipeline.types.artifact_list._deserialize_aws_json_1_1(
                data["inputArtifacts"]
            )
        )
    if data.get("outputArtifacts") is not None:
        import capo_codepipeline.types.artifact_list

        out["output_artifacts"] = (
            capo_codepipeline.types.artifact_list._deserialize_aws_json_1_1(
                data["outputArtifacts"]
            )
        )
    if data.get("artifactCredentials") is not None:
        import capo_codepipeline.types.aws_session_credentials

        out["artifact_credentials"] = (
            capo_codepipeline.types.aws_session_credentials._deserialize_aws_json_1_1(
                data["artifactCredentials"]
            )
        )
    if data.get("continuationToken") is not None:
        out["continuation_token"] = data["continuationToken"]
    if data.get("encryptionKey") is not None:
        import capo_codepipeline.types.encryption_key

        out["encryption_key"] = (
            capo_codepipeline.types.encryption_key._deserialize_aws_json_1_1(
                data["encryptionKey"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> JobData:
    out: JobData = {}  # type: ignore[typeddict-item]
    if data.get("actionTypeId") is not None:
        import capo_codepipeline.types.action_type_id

        out["action_type_id"] = (
            capo_codepipeline.types.action_type_id._deserialize_cbor(
                data["actionTypeId"]
            )
        )
    if data.get("actionConfiguration") is not None:
        import capo_codepipeline.types.action_configuration

        out["action_configuration"] = (
            capo_codepipeline.types.action_configuration._deserialize_cbor(
                data["actionConfiguration"]
            )
        )
    if data.get("pipelineContext") is not None:
        import capo_codepipeline.types.pipeline_context

        out["pipeline_context"] = (
            capo_codepipeline.types.pipeline_context._deserialize_cbor(
                data["pipelineContext"]
            )
        )
    if data.get("inputArtifacts") is not None:
        import capo_codepipeline.types.artifact_list

        out["input_artifacts"] = (
            capo_codepipeline.types.artifact_list._deserialize_cbor(
                data["inputArtifacts"]
            )
        )
    if data.get("outputArtifacts") is not None:
        import capo_codepipeline.types.artifact_list

        out["output_artifacts"] = (
            capo_codepipeline.types.artifact_list._deserialize_cbor(
                data["outputArtifacts"]
            )
        )
    if data.get("artifactCredentials") is not None:
        import capo_codepipeline.types.aws_session_credentials

        out["artifact_credentials"] = (
            capo_codepipeline.types.aws_session_credentials._deserialize_cbor(
                data["artifactCredentials"]
            )
        )
    if data.get("continuationToken") is not None:
        out["continuation_token"] = data["continuationToken"]
    if data.get("encryptionKey") is not None:
        import capo_codepipeline.types.encryption_key

        out["encryption_key"] = (
            capo_codepipeline.types.encryption_key._deserialize_cbor(
                data["encryptionKey"]
            )
        )
    return out


def _redact_sensitive(value: JobData) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "artifact_credentials" in value:
        out["artifact_credentials"] = "*** Sensitive Data Redacted ***"
    return out
