"""Generated from Smithy shape ``com.amazonaws.migrationhuborchestrator#WorkflowStepAutomationConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhuborchestrator.types.platform_command
    import capo_migrationhuborchestrator.types.platform_script_key
    import capo_migrationhuborchestrator.types.run_environment
    import capo_migrationhuborchestrator.types.s3_bucket
    import capo_migrationhuborchestrator.types.target_type


class WorkflowStepAutomationConfiguration(TypedDict, closed=True):
    script_location_s3_bucket: NotRequired[
        "capo_migrationhuborchestrator.types.s3_bucket.S3Bucket"
    ]
    """<p>The Amazon S3 bucket where the script is located.</p>"""
    script_location_s3_key: NotRequired[
        "capo_migrationhuborchestrator.types.platform_script_key.PlatformScriptKey"
    ]
    """<p>The Amazon S3 key for the script location.</p>"""
    command: NotRequired[
        "capo_migrationhuborchestrator.types.platform_command.PlatformCommand"
    ]
    """<p>The command required to run the script.</p>"""
    run_environment: NotRequired[
        "capo_migrationhuborchestrator.types.run_environment.RunEnvironment"
    ]
    """<p>The source or target environment.</p>"""
    target_type: NotRequired[
        "capo_migrationhuborchestrator.types.target_type.TargetType"
    ]
    """<p>The servers on which to run the script.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: WorkflowStepAutomationConfiguration) -> dict:
    out: dict = {}
    if "script_location_s3_bucket" in value:
        out["scriptLocationS3Bucket"] = value["script_location_s3_bucket"]
    if "script_location_s3_key" in value:
        import capo_migrationhuborchestrator.types.platform_script_key

        out["scriptLocationS3Key"] = (
            capo_migrationhuborchestrator.types.platform_script_key._serialize_json(
                value["script_location_s3_key"]
            )
        )
    if "command" in value:
        import capo_migrationhuborchestrator.types.platform_command

        out["command"] = (
            capo_migrationhuborchestrator.types.platform_command._serialize_json(
                value["command"]
            )
        )
    if "run_environment" in value:
        out["runEnvironment"] = value["run_environment"]
    if "target_type" in value:
        out["targetType"] = value["target_type"]
    return out


def _deserialize_json(data: dict) -> WorkflowStepAutomationConfiguration:
    out: WorkflowStepAutomationConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("scriptLocationS3Bucket") is not None:
        out["script_location_s3_bucket"] = data["scriptLocationS3Bucket"]
    if data.get("scriptLocationS3Key") is not None:
        import capo_migrationhuborchestrator.types.platform_script_key

        out["script_location_s3_key"] = (
            capo_migrationhuborchestrator.types.platform_script_key._deserialize_json(
                data["scriptLocationS3Key"]
            )
        )
    if data.get("command") is not None:
        import capo_migrationhuborchestrator.types.platform_command

        out["command"] = (
            capo_migrationhuborchestrator.types.platform_command._deserialize_json(
                data["command"]
            )
        )
    if data.get("runEnvironment") is not None:
        out["run_environment"] = data["runEnvironment"]
    if data.get("targetType") is not None:
        out["target_type"] = data["targetType"]
    return out
