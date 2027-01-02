"""Generated from Smithy shape ``com.amazonaws.ssmquicksetup#StatusSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_ssm_quicksetup.types.status
    import capo_ssm_quicksetup.types.status_details
    import capo_ssm_quicksetup.types.status_type


class StatusSummary(TypedDict, closed=True):
    status_type: "capo_ssm_quicksetup.types.status_type.StatusType"
    """<p>The type of a status summary.</p>"""
    status: NotRequired["capo_ssm_quicksetup.types.status.Status"]
    """<p>The current status.</p>"""
    status_message: NotRequired["str"]
    """<p>When applicable, returns an informational message relevant to the current status and status type of the status summary object. We don't recommend implementing parsing logic around this value since the messages returned can vary in format.</p>"""
    last_updated_at: "datetime.datetime"
    """<p>The datetime stamp when the status was last updated.</p>"""
    status_details: NotRequired[
        "capo_ssm_quicksetup.types.status_details.StatusDetails"
    ]
    """<p>Details about the status.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StatusSummary:
    out: StatusSummary = {}  # type: ignore[typeddict-item]
    if data.get("StatusType") is not None:
        import capo_ssm_quicksetup.types.status_type

        out["status_type"] = capo_ssm_quicksetup.types.status_type._deserialize_json(
            data["StatusType"]
        )
    else:
        import typing

        out["status_type"] = typing.cast(
            "capo_ssm_quicksetup.types.status_type.StatusType", ""
        )
    if data.get("Status") is not None:
        import capo_ssm_quicksetup.types.status

        out["status"] = capo_ssm_quicksetup.types.status._deserialize_json(
            data["Status"]
        )
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    if data.get("LastUpdatedAt") is not None:
        import datetime

        out["last_updated_at"] = datetime.datetime.fromisoformat(
            data["LastUpdatedAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["last_updated_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("StatusDetails") is not None:
        import capo_ssm_quicksetup.types.status_details

        out["status_details"] = (
            capo_ssm_quicksetup.types.status_details._deserialize_json(
                data["StatusDetails"]
            )
        )
    return out
