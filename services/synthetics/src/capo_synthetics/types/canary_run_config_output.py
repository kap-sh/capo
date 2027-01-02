"""Generated from Smithy shape ``com.amazonaws.synthetics#CanaryRunConfigOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_synthetics.types.ephemeral_storage_size
    import capo_synthetics.types.max_fifteen_minutes_in_seconds
    import capo_synthetics.types.max_size3008
    import capo_synthetics.types.nullable_boolean


class CanaryRunConfigOutput(TypedDict, closed=True):
    timeout_in_seconds: NotRequired[
        "capo_synthetics.types.max_fifteen_minutes_in_seconds.MaxFifteenMinutesInSeconds"
    ]
    """<p>How long the canary is allowed to run before it must stop.</p>"""
    memory_in_mb: NotRequired["capo_synthetics.types.max_size3008.MaxSize3008"]
    """<p>The maximum amount of memory available to the canary while it is running, in MB. This value must be a multiple of 64.</p>"""
    active_tracing: NotRequired[
        "capo_synthetics.types.nullable_boolean.NullableBoolean"
    ]
    """<p>Displays whether this canary run used active X-Ray tracing. </p>"""
    ephemeral_storage: NotRequired[
        "capo_synthetics.types.ephemeral_storage_size.EphemeralStorageSize"
    ]
    """<p>Specifies the amount of ephemeral storage (in MB) to allocate for the canary run during execution. This temporary storage is used for storing canary run artifacts (which are uploaded to an Amazon S3 bucket at the end of the run), and any canary browser operations. This temporary storage is cleared after the run is completed. Default storage value is 1024 MB.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CanaryRunConfigOutput:
    out: CanaryRunConfigOutput = {}  # type: ignore[typeddict-item]
    if data.get("TimeoutInSeconds") is not None:
        out["timeout_in_seconds"] = data["TimeoutInSeconds"]
    if data.get("MemoryInMB") is not None:
        out["memory_in_mb"] = data["MemoryInMB"]
    if data.get("ActiveTracing") is not None:
        out["active_tracing"] = data["ActiveTracing"]
    if data.get("EphemeralStorage") is not None:
        out["ephemeral_storage"] = data["EphemeralStorage"]
    return out
