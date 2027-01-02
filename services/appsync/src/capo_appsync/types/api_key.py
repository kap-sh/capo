"""Generated from Smithy shape ``com.amazonaws.appsync#ApiKey``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.long
    import capo_appsync.types.string


class ApiKey(TypedDict, closed=True):
    id: NotRequired["capo_appsync.types.string.String"]
    """<p>The API key ID.</p>"""
    description: NotRequired["capo_appsync.types.string.String"]
    """<p>A description of the purpose of the API key.</p>"""
    expires: "capo_appsync.types.long.Long"
    """<p>The time after which the API key expires. The date is represented as seconds since the epoch, rounded down to the nearest hour.</p>"""
    deletes: "capo_appsync.types.long.Long"
    """<p>The time after which the API key is deleted. The date is represented as seconds since the epoch, rounded down to the nearest hour.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ApiKey:
    out: ApiKey = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("expires") is not None:
        out["expires"] = data["expires"]
    else:
        out["expires"] = 0
    if data.get("deletes") is not None:
        out["deletes"] = data["deletes"]
    else:
        out["deletes"] = 0
    return out
