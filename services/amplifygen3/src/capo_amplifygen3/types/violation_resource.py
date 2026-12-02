"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ViolationResource``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.violation_resource_arn


class ViolationResource(TypedDict, closed=True):
    arn: "capo_amplifygen3.types.violation_resource_arn.ViolationResourceArn"
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ViolationResource) -> dict:
    out: dict = {}
    out["Arn"] = value["arn"]
    return out


def deserialize_json(data: dict) -> ViolationResource:
    out: ViolationResource = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    else:
        out["arn"] = ""
    return out
