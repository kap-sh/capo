"""Generated from Smithy shape ``com.amazonaws.proton#GetServiceInstanceSyncStatusOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_proton.types.resource_sync_attempt
    import capo_proton.types.revision


class GetServiceInstanceSyncStatusOutput(TypedDict, closed=True):
    latest_sync: NotRequired[
        "capo_proton.types.resource_sync_attempt.ResourceSyncAttempt"
    ]
    """<p>The detailed data of the latest sync with the service instance.</p>"""
    latest_successful_sync: NotRequired[
        "capo_proton.types.resource_sync_attempt.ResourceSyncAttempt"
    ]
    """<p>The detailed data of the latest successful sync with the service instance.</p>"""
    desired_state: NotRequired["capo_proton.types.revision.Revision"]
    """<p>The service instance sync desired state that's returned by Proton</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetServiceInstanceSyncStatusOutput:
    out: GetServiceInstanceSyncStatusOutput = {}  # type: ignore[typeddict-item]
    if data.get("latestSync") is not None:
        import capo_proton.types.resource_sync_attempt

        out["latest_sync"] = (
            capo_proton.types.resource_sync_attempt._deserialize_aws_json_1_0(
                data["latestSync"]
            )
        )
    if data.get("latestSuccessfulSync") is not None:
        import capo_proton.types.resource_sync_attempt

        out["latest_successful_sync"] = (
            capo_proton.types.resource_sync_attempt._deserialize_aws_json_1_0(
                data["latestSuccessfulSync"]
            )
        )
    if data.get("desiredState") is not None:
        import capo_proton.types.revision

        out["desired_state"] = capo_proton.types.revision._deserialize_aws_json_1_0(
            data["desiredState"]
        )
    return out
