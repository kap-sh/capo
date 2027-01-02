"""Generated from Smithy shape ``com.amazonaws.synthetics#CanaryRun``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_synthetics.types.browser_type
    import capo_synthetics.types.canary_dry_run_config_output
    import capo_synthetics.types.canary_name
    import capo_synthetics.types.canary_run_status
    import capo_synthetics.types.canary_run_timeline
    import capo_synthetics.types.location
    import capo_synthetics.types.retry_attempt
    import capo_synthetics.types.string
    import capo_synthetics.types.uuid


class CanaryRun(TypedDict, closed=True):
    id: NotRequired["capo_synthetics.types.uuid.UUID"]
    """<p>A unique ID that identifies this canary run.</p>"""
    scheduled_run_id: NotRequired["capo_synthetics.types.uuid.UUID"]
    """<p>The ID of the scheduled canary run.</p>"""
    retry_attempt: NotRequired["capo_synthetics.types.retry_attempt.RetryAttempt"]
    """<p>The count in number of the retry attempt.</p>"""
    name: NotRequired["capo_synthetics.types.canary_name.CanaryName"]
    """<p>The name of the canary.</p>"""
    status: NotRequired["capo_synthetics.types.canary_run_status.CanaryRunStatus"]
    """<p>The status of this run.</p>"""
    timeline: NotRequired["capo_synthetics.types.canary_run_timeline.CanaryRunTimeline"]
    """<p>A structure that contains the start and end times of this run.</p>"""
    artifact_s3_location: NotRequired["capo_synthetics.types.string.String"]
    """<p>The location where the canary stored artifacts from the run. Artifacts include the log file, screenshots, and HAR files.</p>"""
    dry_run_config: NotRequired[
        "capo_synthetics.types.canary_dry_run_config_output.CanaryDryRunConfigOutput"
    ]
    """<p>Returns the dry run configurations for a canary.</p>"""
    browser_type: NotRequired["capo_synthetics.types.browser_type.BrowserType"]
    """<p>The browser type associated with this canary run.</p>"""
    location: NotRequired["capo_synthetics.types.location.Location"]
    """<p>The Amazon Web Services Region where this canary run was executed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CanaryRun:
    out: CanaryRun = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("ScheduledRunId") is not None:
        out["scheduled_run_id"] = data["ScheduledRunId"]
    if data.get("RetryAttempt") is not None:
        out["retry_attempt"] = data["RetryAttempt"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Status") is not None:
        import capo_synthetics.types.canary_run_status

        out["status"] = capo_synthetics.types.canary_run_status._deserialize_json(
            data["Status"]
        )
    if data.get("Timeline") is not None:
        import capo_synthetics.types.canary_run_timeline

        out["timeline"] = capo_synthetics.types.canary_run_timeline._deserialize_json(
            data["Timeline"]
        )
    if data.get("ArtifactS3Location") is not None:
        out["artifact_s3_location"] = data["ArtifactS3Location"]
    if data.get("DryRunConfig") is not None:
        import capo_synthetics.types.canary_dry_run_config_output

        out["dry_run_config"] = (
            capo_synthetics.types.canary_dry_run_config_output._deserialize_json(
                data["DryRunConfig"]
            )
        )
    if data.get("BrowserType") is not None:
        import capo_synthetics.types.browser_type

        out["browser_type"] = capo_synthetics.types.browser_type._deserialize_json(
            data["BrowserType"]
        )
    if data.get("Location") is not None:
        out["location"] = data["Location"]
    return out
