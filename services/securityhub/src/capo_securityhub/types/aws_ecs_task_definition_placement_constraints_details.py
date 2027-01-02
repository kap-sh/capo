"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEcsTaskDefinitionPlacementConstraintsDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsEcsTaskDefinitionPlacementConstraintsDetails(TypedDict, closed=True):
    expression: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>A cluster query language expression to apply to the constraint.</p>"""
    type: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The type of constraint.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsEcsTaskDefinitionPlacementConstraintsDetails) -> dict:
    out: dict = {}
    if "expression" in value:
        out["Expression"] = value["expression"]
    if "type" in value:
        out["Type"] = value["type"]
    return out


def _deserialize_json(data: dict) -> AwsEcsTaskDefinitionPlacementConstraintsDetails:
    out: AwsEcsTaskDefinitionPlacementConstraintsDetails = {}  # type: ignore[typeddict-item]
    if data.get("Expression") is not None:
        out["expression"] = data["Expression"]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    return out
