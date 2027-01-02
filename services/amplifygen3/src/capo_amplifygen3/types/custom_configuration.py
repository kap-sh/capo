"""Generated from Smithy shape ``com.amazonaws.amplifygen3#CustomConfiguration``."""

from typing_extensions import NotRequired, TypedDict


class CustomConfiguration(TypedDict, closed=True):
    resource_arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CustomConfiguration) -> dict:
    out: dict = {}
    if "resource_arn" in value:
        out["ResourceArn"] = value["resource_arn"]
    return out


def _deserialize_json(data: dict) -> CustomConfiguration:
    out: CustomConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    return out
