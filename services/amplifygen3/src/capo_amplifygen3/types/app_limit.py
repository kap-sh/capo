"""Generated from Smithy shape ``com.amazonaws.amplifygen3#AppLimit``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.violation_resource_arn


class AppLimit(TypedDict, closed=True):
    arn: "capo_amplifygen3.types.violation_resource_arn.ViolationResourceArn"
    """<p>The Amazon Resource Name (ARN) of the app.</p>"""
    region: "str"
    """<p>The AWS Region of the app.</p>"""
    current: "int"
    """<p>The app's current usage.</p>"""
    target_limit: "int"
    """<p>The target plan's limit for each app.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AppLimit) -> dict:
    out: dict = {}
    out["Arn"] = value["arn"]
    out["Region"] = value["region"]
    out["Current"] = value["current"]
    out["TargetLimit"] = value["target_limit"]
    return out


def deserialize_json(data: dict) -> AppLimit:
    out: AppLimit = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    else:
        out["arn"] = ""
    if data.get("Region") is not None:
        out["region"] = data["Region"]
    else:
        out["region"] = ""
    if data.get("Current") is not None:
        out["current"] = data["Current"]
    else:
        out["current"] = 0
    if data.get("TargetLimit") is not None:
        out["target_limit"] = data["TargetLimit"]
    else:
        out["target_limit"] = 0
    return out
