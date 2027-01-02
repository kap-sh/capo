"""Generated from Smithy shape ``com.amazonaws.ecs#TimeoutConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.duration


class TimeoutConfiguration(TypedDict, closed=True):
    idle_timeout_seconds: NotRequired["capo_ecs.types.duration.Duration"]
    """<p>The amount of time in seconds a connection will stay active while idle. A value of <code>0</code> can be set to disable <code>idleTimeout</code>.</p> <p>The <code>idleTimeout</code> default for <code>HTTP</code>/<code>HTTP2</code>/<code>GRPC</code> is 5 minutes.</p> <p>The <code>idleTimeout</code> default for <code>TCP</code> is 1 hour.</p>"""
    per_request_timeout_seconds: NotRequired["capo_ecs.types.duration.Duration"]
    """<p>The amount of time waiting for the upstream to respond with a complete response per request. A value of <code>0</code> can be set to disable <code>perRequestTimeout</code>. <code>perRequestTimeout</code> can only be set if Service Connect <code>appProtocol</code> isn't <code>TCP</code>. Only <code>idleTimeout</code> is allowed for <code>TCP</code> <code>appProtocol</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TimeoutConfiguration) -> dict:
    out: dict = {}
    if "idle_timeout_seconds" in value:
        out["idleTimeoutSeconds"] = value["idle_timeout_seconds"]
    if "per_request_timeout_seconds" in value:
        out["perRequestTimeoutSeconds"] = value["per_request_timeout_seconds"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> TimeoutConfiguration:
    out: TimeoutConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("idleTimeoutSeconds") is not None:
        out["idle_timeout_seconds"] = data["idleTimeoutSeconds"]
    if data.get("perRequestTimeoutSeconds") is not None:
        out["per_request_timeout_seconds"] = data["perRequestTimeoutSeconds"]
    return out
