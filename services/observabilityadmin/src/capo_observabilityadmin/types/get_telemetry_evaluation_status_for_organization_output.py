"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#GetTelemetryEvaluationStatusForOrganizationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.failure_reason
    import capo_observabilityadmin.types.region
    import capo_observabilityadmin.types.region_statuses
    import capo_observabilityadmin.types.status


class GetTelemetryEvaluationStatusForOrganizationOutput(TypedDict, closed=True):
    status: NotRequired["capo_observabilityadmin.types.status.Status"]
    """<p> The onboarding status of the telemetry config feature for the organization. </p>"""
    failure_reason: NotRequired[
        "capo_observabilityadmin.types.failure_reason.FailureReason"
    ]
    """<p> This field describes the reason for the failure status. The field will only be populated if <code>Status</code> is <code>FAILED_START</code> or <code>FAILED_STOP</code>. </p>"""
    home_region: NotRequired["capo_observabilityadmin.types.region.Region"]
    """<p> The Amazon Web Services Region that is designated as the home region for multi-region telemetry evaluation for the organization. The home region is the single management point for all multi-region operations on this organization. This field is only present when multi-region telemetry evaluation is active. </p>"""
    region_statuses: NotRequired[
        "capo_observabilityadmin.types.region_statuses.RegionStatuses"
    ]
    """<p> A list of per-region telemetry evaluation statuses for the organization. Each entry indicates the evaluation status for a specific spoke region included in the multi-region configuration. This field is only present when multi-region telemetry evaluation is active. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTelemetryEvaluationStatusForOrganizationOutput:
    out: GetTelemetryEvaluationStatusForOrganizationOutput = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_observabilityadmin.types.status

        out["status"] = capo_observabilityadmin.types.status._deserialize_json(
            data["Status"]
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    if data.get("HomeRegion") is not None:
        out["home_region"] = data["HomeRegion"]
    if data.get("RegionStatuses") is not None:
        import capo_observabilityadmin.types.region_statuses

        out["region_statuses"] = (
            capo_observabilityadmin.types.region_statuses._deserialize_json(
                data["RegionStatuses"]
            )
        )
    return out
