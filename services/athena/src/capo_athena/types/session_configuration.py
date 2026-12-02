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
def serialize_json(value: SessionConfiguration) -> dict:
    out: dict = {}
    if "execution_role" in value:
        out["ExecutionRole"] = value["execution_role"]
    if "working_directory" in value:
        out["WorkingDirectory"] = value["working_directory"]
    if "idle_timeout_seconds" in value:
        out["IdleTimeoutSeconds"] = value["idle_timeout_seconds"]
    if "session_idle_timeout_in_minutes" in value:
        out["SessionIdleTimeoutInMinutes"] = value["session_idle_timeout_in_minutes"]
    if "encryption_configuration" in value:
        import capo_athena.types.encryption_configuration

        out["EncryptionConfiguration"] = (
            capo_athena.types.encryption_configuration.serialize_json(
                value["encryption_configuration"]
            )
        )
    return out


def deserialize_json(data: dict) -> SessionConfiguration:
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
            capo_athena.types.encryption_configuration.deserialize_json(
                data["EncryptionConfiguration"]
            )
        )
    return out
