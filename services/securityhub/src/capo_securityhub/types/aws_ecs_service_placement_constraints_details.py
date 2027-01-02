"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEcsServicePlacementConstraintsDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsEcsServicePlacementConstraintsDetails(TypedDict, closed=True):
    expression: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>A cluster query language expression to apply to the constraint. You cannot specify an expression if the constraint type is <code>distinctInstance</code>.</p>"""
    type: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The type of constraint. Use <code>distinctInstance</code> to run each task in a particular group on a different container instance. Use <code>memberOf</code> to restrict the selection to a group of valid candidates.</p> <p>Valid values: <code>distinctInstance</code> | <code>memberOf</code> </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsEcsServicePlacementConstraintsDetails) -> dict:
    out: dict = {}
    if "expression" in value:
        out["Expression"] = value["expression"]
    if "type" in value:
        out["Type"] = value["type"]
    return out


def _deserialize_json(data: dict) -> AwsEcsServicePlacementConstraintsDetails:
    out: AwsEcsServicePlacementConstraintsDetails = {}  # type: ignore[typeddict-item]
    if data.get("Expression") is not None:
        out["expression"] = data["Expression"]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    return out
