"""Generated from Smithy shape ``com.amazonaws.appmonetization#GetAppResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.app


class GetAppResponse(TypedDict, closed=True):
    app: "capo_appmonetization.types.app.App"
    """The requested app."""


# --- restJson1 ser/de ---
def serialize_json(value: GetAppResponse) -> dict:
    out: dict = {}
    import capo_appmonetization.types.app

    out["app"] = capo_appmonetization.types.app.serialize_json(value["app"])
    return out


def deserialize_json(data: dict) -> GetAppResponse:
    out: GetAppResponse = {}  # type: ignore[typeddict-item]
    if data.get("app") is not None:
        import capo_appmonetization.types.app

        out["app"] = capo_appmonetization.types.app.deserialize_json(data["app"])
    else:
        raise DeserializationError("GetAppResponse.app required")
    return out
