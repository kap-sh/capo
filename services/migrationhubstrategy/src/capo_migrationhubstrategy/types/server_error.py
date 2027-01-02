"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#ServerError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.server_error_category


class ServerError(TypedDict, closed=True):
    server_error_category: NotRequired[
        "capo_migrationhubstrategy.types.server_error_category.ServerErrorCategory"
    ]
    """<p>The error category of server analysis.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ServerError:
    out: ServerError = {}  # type: ignore[typeddict-item]
    if data.get("serverErrorCategory") is not None:
        out["server_error_category"] = data["serverErrorCategory"]
    return out
