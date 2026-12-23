"""Generated from Smithy shape ``com.amazonaws.mpa#DeletionFailureDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mpa.types.string


class DeletionFailureDetail(TypedDict, closed=True):
    service_name: NotRequired["capo_mpa.types.string.String"]
    """<p>The name of the service that prevented the team from being deleted.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeletionFailureDetail) -> dict:
    out: dict = {}
    if "service_name" in value:
        out["ServiceName"] = value["service_name"]
    return out


def deserialize_json(data: dict) -> DeletionFailureDetail:
    out: DeletionFailureDetail = {}  # type: ignore[typeddict-item]
    if data.get("ServiceName") is not None:
        out["service_name"] = data["ServiceName"]
    return out
