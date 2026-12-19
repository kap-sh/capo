"""Generated from Smithy shape ``com.amazonaws.continuum#DeliveredChangeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_continuum.types.delivered_change_request_state


class DeliveredChangeRequest(TypedDict, closed=True):
    state: "capo_continuum.types.delivered_change_request_state.DeliveredChangeRequestState"
    """<p>Whether the pull or merge request is still open, was merged, or was closed without being merged.</p>"""
    merged_at: NotRequired["datetime.datetime"]
    """<p>When it was merged. Present only when <code>state</code> is MERGED and the provider reported the time.</p>"""
    closed_at: NotRequired["datetime.datetime"]
    """<p>When it was closed, merged or not. Absent while it is open.</p>"""
    checked_at: "datetime.datetime"
    """<p>When Continuum last read it from the provider.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeliveredChangeRequest) -> dict:
    out: dict = {}
    import capo_continuum.types.delivered_change_request_state

    out["state"] = capo_continuum.types.delivered_change_request_state.serialize_json(
        value["state"]
    )
    if "merged_at" in value:
        import capo_continuum._protocol.serialize

        out["mergedAt"] = capo_continuum._protocol.serialize.fmt_date_time(
            value["merged_at"]
        )
    if "closed_at" in value:
        import capo_continuum._protocol.serialize

        out["closedAt"] = capo_continuum._protocol.serialize.fmt_date_time(
            value["closed_at"]
        )
    import capo_continuum._protocol.serialize

    out["checkedAt"] = capo_continuum._protocol.serialize.fmt_date_time(
        value["checked_at"]
    )
    return out


def deserialize_json(data: dict) -> DeliveredChangeRequest:
    out: DeliveredChangeRequest = {}  # type: ignore[typeddict-item]
    if data.get("state") is not None:
        import capo_continuum.types.delivered_change_request_state

        out["state"] = (
            capo_continuum.types.delivered_change_request_state.deserialize_json(
                data["state"]
            )
        )
    else:
        import typing

        out["state"] = typing.cast(
            "capo_continuum.types.delivered_change_request_state.DeliveredChangeRequestState",
            "",
        )
    if data.get("mergedAt") is not None:
        import datetime

        out["merged_at"] = datetime.datetime.fromisoformat(
            data["mergedAt"].replace("Z", "+00:00")
        )
    if data.get("closedAt") is not None:
        import datetime

        out["closed_at"] = datetime.datetime.fromisoformat(
            data["closedAt"].replace("Z", "+00:00")
        )
    if data.get("checkedAt") is not None:
        import datetime

        out["checked_at"] = datetime.datetime.fromisoformat(
            data["checkedAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["checked_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
