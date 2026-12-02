"""Generated from Smithy shape ``com.amazonaws.appmonetization#CreateAppResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.app


class CreateAppResponse(TypedDict, closed=True):
    app: "capo_appmonetization.types.app.App"
    """The created app, carrying its service-assigned appId and initial status. On an idempotent replay with the same clientToken, this is the app the original call created."""


# --- restJson1 ser/de ---
def serialize_json(value: CreateAppResponse) -> dict:
    out: dict = {}
    import capo_appmonetization.types.app

    out["app"] = capo_appmonetization.types.app.serialize_json(value["app"])
    return out


def deserialize_json(data: dict) -> CreateAppResponse:
    out: CreateAppResponse = {}  # type: ignore[typeddict-item]
    if data.get("app") is not None:
        import capo_appmonetization.types.app

        out["app"] = capo_appmonetization.types.app.deserialize_json(data["app"])
    else:
        raise DeserializationError("CreateAppResponse.app required")
    return out
