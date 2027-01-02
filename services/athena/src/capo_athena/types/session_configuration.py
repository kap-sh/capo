"""Generated from Smithy shape ``com.amazonaws.athena#SessionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.encryption_configuration
    import capo_athena.types.long
    import capo_athena.types.result_output_location
    import capo_athena.types.role_arn
    import capo_athena.types.session_idle_timeout_in_minutes


class SessionConfiguration(TypedDict, closed=True):
    execution_role: NotRequired["capo_athena.types.role_arn.RoleArn"]
    """<p>The ARN of the execution role used to access user resources for Spark sessions and Identity Center enabled workgroups. This property applies only to Spark enabled workgroups and Identity Center enabled workgroups.</p>"""
    working_directory: NotRequired[
        "capo_athena.types.result_output_location.ResultOutputLocation"
    ]
    """<p>The Amazon S3 location that stores information for the notebook.</p>"""
    idle_timeout_seconds: NotRequired["capo_athena.types.long.Long"]
    """<p>The idle timeout in seconds for the session.</p>"""
    session_idle_timeout_in_minutes: NotRequired[
        "capo_athena.types.session_idle_timeout_in_minutes.SessionIdleTimeoutInMinutes"
    ]
    """<p>The idle timeout in seconds for the session.</p>"""
    encryption_configuration: NotRequired[
        "capo_athena.types.encryption_configuration.EncryptionConfiguration"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SessionConfiguration:
    out: SessionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("ExecutionRole") is not None:
        out["execution_role"] = data["ExecutionRole"]
    if data.get("WorkingDirectory") is not None:
        out["working_directory"] = data["WorkingDirectory"]
    if data.get("IdleTimeoutSeconds") is not None:
        out["idle_timeout_seconds"] = data["IdleTimeoutSeconds"]
    if data.get("SessionIdleTimeoutInMinutes") is not None:
        out["session_idle_timeout_in_minutes"] = data["SessionIdleTimeoutInMinutes"]
    if data.get("EncryptionConfiguration") is not None:
        import capo_athena.types.encryption_configuration

        out["encryption_configuration"] = (
            capo_athena.types.encryption_configuration._deserialize_json(
                data["EncryptionConfiguration"]
            )
        )
    return out
