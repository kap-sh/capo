"""Generated from Smithy shape ``com.amazonaws.appsync#UpdateTypeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.type


class UpdateTypeResponse(TypedDict, closed=True):
    type: NotRequired["capo_appsync.types.type.Type"]
    """<p>The updated <code>Type</code> object.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateTypeResponse:
    out: UpdateTypeResponse = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        import capo_appsync.types.type

        out["type"] = capo_appsync.types.type._deserialize_json(data["type"])
    return out
