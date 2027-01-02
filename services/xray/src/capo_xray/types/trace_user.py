"""Generated from Smithy shape ``com.amazonaws.xray#TraceUser``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.service_ids
    import capo_xray.types.string


class TraceUser(TypedDict, closed=True):
    user_name: NotRequired["capo_xray.types.string.String"]
    """<p>The user's name.</p>"""
    service_ids: NotRequired["capo_xray.types.service_ids.ServiceIds"]
    """<p>Services that the user's request hit.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TraceUser:
    out: TraceUser = {}  # type: ignore[typeddict-item]
    if data.get("UserName") is not None:
        out["user_name"] = data["UserName"]
    if data.get("ServiceIds") is not None:
        import capo_xray.types.service_ids

        out["service_ids"] = capo_xray.types.service_ids._deserialize_json(
            data["ServiceIds"]
        )
    return out
