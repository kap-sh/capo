"""Generated from Smithy shape ``com.amazonaws.apiportal#ManagedApiFinding``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_apiportal.types.finding_reason
    import capo_apiportal.types.posture_status


class ManagedApiFinding(TypedDict, closed=True):
    posture_id: NotRequired["str"]
    """The identifier of the posture check that produced the finding."""
    posture_status: NotRequired["capo_apiportal.types.posture_status.PostureStatus"]
    reason: NotRequired["capo_apiportal.types.finding_reason.FindingReason"]
    updated_at: NotRequired["datetime.datetime"]
    """When the finding was last updated."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ManagedApiFinding:
    out: ManagedApiFinding = {}  # type: ignore[typeddict-item]
    if data.get("postureId") is not None:
        out["posture_id"] = data["postureId"]
    if data.get("postureStatus") is not None:
        import capo_apiportal.types.posture_status

        out["posture_status"] = capo_apiportal.types.posture_status._deserialize_json(
            data["postureStatus"]
        )
    if data.get("reason") is not None:
        import capo_apiportal.types.finding_reason

        out["reason"] = capo_apiportal.types.finding_reason._deserialize_json(
            data["reason"]
        )
    if data.get("updatedAt") is not None:
        import capo_apiportal.types._prelude.timestamp

        out["updated_at"] = capo_apiportal.types._prelude.timestamp._deserialize_json(
            data["updatedAt"]
        )
    return out
