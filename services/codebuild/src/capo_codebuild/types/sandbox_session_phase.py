"""Generated from Smithy shape ``com.amazonaws.codebuild#SandboxSessionPhase``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codebuild.types.phase_contexts
    import capo_codebuild.types.status_type
    import capo_codebuild.types.string
    import capo_codebuild.types.timestamp
    import capo_codebuild.types.wrapper_long


class SandboxSessionPhase(TypedDict, closed=True):
    phase_type: NotRequired["capo_codebuild.types.string.String"]
    """<p>The name of the sandbox phase.</p>"""
    phase_status: NotRequired["capo_codebuild.types.status_type.StatusType"]
    """<p>The current status of the sandbox phase. Valid values include:</p> <dl> <dt>FAILED</dt> <dd> <p>The sandbox phase failed.</p> </dd> <dt>FAULT</dt> <dd> <p>The sandbox phase faulted.</p> </dd> <dt>IN_PROGRESS</dt> <dd> <p>The sandbox phase is still in progress.</p> </dd> <dt>STOPPED</dt> <dd> <p>The sandbox phase stopped.</p> </dd> <dt>SUCCEEDED</dt> <dd> <p>The sandbox phase succeeded.</p> </dd> <dt>TIMED_OUT</dt> <dd> <p>The sandbox phase timed out.</p> </dd> </dl>"""
    start_time: NotRequired["capo_codebuild.types.timestamp.Timestamp"]
    """<p>When the sandbox phase started, expressed in Unix time format.</p>"""
    end_time: NotRequired["capo_codebuild.types.timestamp.Timestamp"]
    """<p>When the sandbox phase ended, expressed in Unix time format.</p>"""
    duration_in_seconds: NotRequired["capo_codebuild.types.wrapper_long.WrapperLong"]
    """<p>How long, in seconds, between the starting and ending times of the sandbox's phase.</p>"""
    contexts: NotRequired["capo_codebuild.types.phase_contexts.PhaseContexts"]
    """<p> An array of <code>PhaseContext</code> objects. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SandboxSessionPhase:
    out: SandboxSessionPhase = {}  # type: ignore[typeddict-item]
    if data.get("phaseType") is not None:
        out["phase_type"] = data["phaseType"]
    if data.get("phaseStatus") is not None:
        import capo_codebuild.types.status_type

        out["phase_status"] = (
            capo_codebuild.types.status_type._deserialize_aws_json_1_1(
                data["phaseStatus"]
            )
        )
    if data.get("startTime") is not None:
        import capo_codebuild.types.timestamp

        out["start_time"] = capo_codebuild.types.timestamp._deserialize_aws_json_1_1(
            data["startTime"]
        )
    if data.get("endTime") is not None:
        import capo_codebuild.types.timestamp

        out["end_time"] = capo_codebuild.types.timestamp._deserialize_aws_json_1_1(
            data["endTime"]
        )
    if data.get("durationInSeconds") is not None:
        out["duration_in_seconds"] = data["durationInSeconds"]
    if data.get("contexts") is not None:
        import capo_codebuild.types.phase_contexts

        out["contexts"] = capo_codebuild.types.phase_contexts._deserialize_aws_json_1_1(
            data["contexts"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> SandboxSessionPhase:
    out: SandboxSessionPhase = {}  # type: ignore[typeddict-item]
    if data.get("phaseType") is not None:
        out["phase_type"] = data["phaseType"]
    if data.get("phaseStatus") is not None:
        import capo_codebuild.types.status_type

        out["phase_status"] = capo_codebuild.types.status_type._deserialize_cbor(
            data["phaseStatus"]
        )
    if data.get("startTime") is not None:
        import capo_codebuild.types.timestamp

        out["start_time"] = capo_codebuild.types.timestamp._deserialize_cbor(
            data["startTime"]
        )
    if data.get("endTime") is not None:
        import capo_codebuild.types.timestamp

        out["end_time"] = capo_codebuild.types.timestamp._deserialize_cbor(
            data["endTime"]
        )
    if data.get("durationInSeconds") is not None:
        out["duration_in_seconds"] = data["durationInSeconds"]
    if data.get("contexts") is not None:
        import capo_codebuild.types.phase_contexts

        out["contexts"] = capo_codebuild.types.phase_contexts._deserialize_cbor(
            data["contexts"]
        )
    return out
