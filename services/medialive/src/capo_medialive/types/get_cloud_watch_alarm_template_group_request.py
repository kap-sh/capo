"""Generated from Smithy shape ``com.amazonaws.medialive#GetCloudWatchAlarmTemplateGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string


class GetCloudWatchAlarmTemplateGroupRequest(TypedDict, closed=True):
    identifier: "capo_medialive.types.__string.__string"
    """A cloudwatch alarm template group's identifier. Can be either be its id or current name."""


# --- restJson1 ser/de ---
def serialize_json(value: GetCloudWatchAlarmTemplateGroupRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetCloudWatchAlarmTemplateGroupRequest:
    out: GetCloudWatchAlarmTemplateGroupRequest = {}  # type: ignore[typeddict-item]
    if data.get("Identifier") is not None:
        out["identifier"] = data["Identifier"]
    else:
        out["identifier"] = ""
    return out
