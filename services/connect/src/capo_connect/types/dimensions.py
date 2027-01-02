"""Generated from Smithy shape ``com.amazonaws.connect#Dimensions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.agent_status_identifier
    import capo_connect.types.channel
    import capo_connect.types.queue_reference
    import capo_connect.types.routing_expression
    import capo_connect.types.routing_profile_reference
    import capo_connect.types.subtype
    import capo_connect.types.validation_test_type


class Dimensions(TypedDict, closed=True):
    queue: NotRequired["capo_connect.types.queue_reference.QueueReference"]
    """<p>Information about the queue for which metrics are returned.</p>"""
    channel: NotRequired["capo_connect.types.channel.Channel"]
    """<p>The channel used for grouping and filters.</p>"""
    routing_profile: NotRequired[
        "capo_connect.types.routing_profile_reference.RoutingProfileReference"
    ]
    routing_step_expression: NotRequired[
        "capo_connect.types.routing_expression.RoutingExpression"
    ]
    """<p>The expression of a step in a routing criteria.</p>"""
    agent_status: NotRequired[
        "capo_connect.types.agent_status_identifier.AgentStatusIdentifier"
    ]
    """<p>Information about the agent status assigned to the user.</p>"""
    subtype: NotRequired["capo_connect.types.subtype.Subtype"]
    """<p>The subtype of the channel used for the contact.</p>"""
    validation_test_type: NotRequired[
        "capo_connect.types.validation_test_type.ValidationTestType"
    ]
    """<p>The testing and simulation type</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Dimensions:
    out: Dimensions = {}  # type: ignore[typeddict-item]
    if data.get("Queue") is not None:
        import capo_connect.types.queue_reference

        out["queue"] = capo_connect.types.queue_reference._deserialize_json(
            data["Queue"]
        )
    if data.get("Channel") is not None:
        import capo_connect.types.channel

        out["channel"] = capo_connect.types.channel._deserialize_json(data["Channel"])
    if data.get("RoutingProfile") is not None:
        import capo_connect.types.routing_profile_reference

        out["routing_profile"] = (
            capo_connect.types.routing_profile_reference._deserialize_json(
                data["RoutingProfile"]
            )
        )
    if data.get("RoutingStepExpression") is not None:
        out["routing_step_expression"] = data["RoutingStepExpression"]
    if data.get("AgentStatus") is not None:
        import capo_connect.types.agent_status_identifier

        out["agent_status"] = (
            capo_connect.types.agent_status_identifier._deserialize_json(
                data["AgentStatus"]
            )
        )
    if data.get("Subtype") is not None:
        out["subtype"] = data["Subtype"]
    if data.get("ValidationTestType") is not None:
        out["validation_test_type"] = data["ValidationTestType"]
    return out
