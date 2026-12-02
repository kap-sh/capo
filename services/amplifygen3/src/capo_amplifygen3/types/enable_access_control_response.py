"""Generated from Smithy shape ``com.amazonaws.amplifygen3#EnableAccessControlResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.access_control_status


class EnableAccessControlResponse(TypedDict, closed=True):
    status: "capo_amplifygen3.types.access_control_status.AccessControlStatus"
    """<p>The status of the access control configuration.</p>"""
    status_reason: NotRequired["str"]
    """<p>The reason for the status.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: EnableAccessControlResponse) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.access_control_status

    out["Status"] = capo_amplifygen3.types.access_control_status.serialize_json(
        value["status"]
    )
    if "status_reason" in value:
        out["StatusReason"] = value["status_reason"]
    return out


def deserialize_json(data: dict) -> EnableAccessControlResponse:
    out: EnableAccessControlResponse = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_amplifygen3.types.access_control_status

        out["status"] = capo_amplifygen3.types.access_control_status.deserialize_json(
            data["Status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_amplifygen3.types.access_control_status.AccessControlStatus", ""
        )
    if data.get("StatusReason") is not None:
        out["status_reason"] = data["StatusReason"]
    return out
