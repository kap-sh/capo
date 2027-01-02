"""Generated from Smithy shape ``com.amazonaws.connect#Step``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.expiry
    import capo_connect.types.expression
    import capo_connect.types.routing_criteria_step_status


class Step(TypedDict, closed=True):
    expiry: NotRequired["capo_connect.types.expiry.Expiry"]
    """<p>An object to specify the expiration of a routing step.</p>"""
    expression: NotRequired["capo_connect.types.expression.Expression"]
    """<p>A tagged union to specify expression for a routing step.</p>"""
    status: NotRequired[
        "capo_connect.types.routing_criteria_step_status.RoutingCriteriaStepStatus"
    ]
    """<p>Represents status of the Routing step.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Step:
    out: Step = {}  # type: ignore[typeddict-item]
    if data.get("Expiry") is not None:
        import capo_connect.types.expiry

        out["expiry"] = capo_connect.types.expiry._deserialize_json(data["Expiry"])
    if data.get("Expression") is not None:
        import capo_connect.types.expression

        out["expression"] = capo_connect.types.expression._deserialize_json(
            data["Expression"]
        )
    if data.get("Status") is not None:
        import capo_connect.types.routing_criteria_step_status

        out["status"] = (
            capo_connect.types.routing_criteria_step_status._deserialize_json(
                data["Status"]
            )
        )
    return out
