"""Generated from Smithy shape ``com.amazonaws.appmonetization#PublishDraftRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id


class PublishDraftRequest(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app."""


# --- restJson1 ser/de ---
def serialize_json(value: PublishDraftRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> PublishDraftRequest:
    out: PublishDraftRequest = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
    return out
