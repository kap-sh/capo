"""Generated from Smithy shape ``com.amazonaws.appsync#CreateApiResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.api


class CreateApiResponse(TypedDict, closed=True):
    api: NotRequired["capo_appsync.types.api.Api"]
    """<p>The <code>Api</code> object.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateApiResponse:
    out: CreateApiResponse = {}  # type: ignore[typeddict-item]
    if data.get("api") is not None:
        import capo_appsync.types.api

        out["api"] = capo_appsync.types.api._deserialize_json(data["api"])
    return out
