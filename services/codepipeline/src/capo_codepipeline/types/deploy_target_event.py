"""Generated from Smithy shape ``com.amazonaws.codepipeline#DeployTargetEvent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codepipeline.types.deploy_target_event_context
    import capo_codepipeline.types.string
    import capo_codepipeline.types.timestamp


class DeployTargetEvent(TypedDict, closed=True):
    name: NotRequired["capo_codepipeline.types.string.String"]
    """<p>The name of the event for the deploy action.</p>"""
    status: NotRequired["capo_codepipeline.types.string.String"]
    """<p>The status of the event for the deploy action.</p>"""
    start_time: NotRequired["capo_codepipeline.types.timestamp.Timestamp"]
    """<p>The start time for the event for the deploy action.</p>"""
    end_time: NotRequired["capo_codepipeline.types.timestamp.Timestamp"]
    """<p>The end time for the event for the deploy action.</p>"""
    context: NotRequired[
        "capo_codepipeline.types.deploy_target_event_context.DeployTargetEventContext"
    ]
    """<p>The context for the event for the deploy action.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeployTargetEvent:
    out: DeployTargetEvent = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("startTime") is not None:
        import capo_codepipeline.types.timestamp

        out["start_time"] = capo_codepipeline.types.timestamp._deserialize_aws_json_1_1(
            data["startTime"]
        )
    if data.get("endTime") is not None:
        import capo_codepipeline.types.timestamp

        out["end_time"] = capo_codepipeline.types.timestamp._deserialize_aws_json_1_1(
            data["endTime"]
        )
    if data.get("context") is not None:
        import capo_codepipeline.types.deploy_target_event_context

        out["context"] = (
            capo_codepipeline.types.deploy_target_event_context._deserialize_aws_json_1_1(
                data["context"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DeployTargetEvent:
    out: DeployTargetEvent = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("startTime") is not None:
        import capo_codepipeline.types.timestamp

        out["start_time"] = capo_codepipeline.types.timestamp._deserialize_cbor(
            data["startTime"]
        )
    if data.get("endTime") is not None:
        import capo_codepipeline.types.timestamp

        out["end_time"] = capo_codepipeline.types.timestamp._deserialize_cbor(
            data["endTime"]
        )
    if data.get("context") is not None:
        import capo_codepipeline.types.deploy_target_event_context

        out["context"] = (
            capo_codepipeline.types.deploy_target_event_context._deserialize_cbor(
                data["context"]
            )
        )
    return out
