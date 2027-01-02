"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsFilterOption``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.string


class AnalyticsFilterOption(TypedDict, closed=True):
    id: NotRequired["capo_connect.types.string.String"]
    """<p>The identifier of the filter.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsFilterOption) -> dict:
    out: dict = {}
    if "id" in value:
        out["Id"] = value["id"]
    return out


def _deserialize_json(data: dict) -> AnalyticsFilterOption:
    out: AnalyticsFilterOption = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    return out
