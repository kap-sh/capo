"""Generated from Smithy shape ``com.amazonaws.amplifygen3#CreateAppResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.app_arn


class CreateAppResponse(TypedDict, closed=True):
    app_arn: "capo_amplifygen3.types.app_arn.AppArn"
    """<p>The Amazon Resource Name (ARN) of the app.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateAppResponse) -> dict:
    out: dict = {}
    out["AppArn"] = value["app_arn"]
    return out


def deserialize_json(data: dict) -> CreateAppResponse:
    out: CreateAppResponse = {}  # type: ignore[typeddict-item]
    if data.get("AppArn") is not None:
        out["app_arn"] = data["AppArn"]
    else:
        out["app_arn"] = ""
    return out
