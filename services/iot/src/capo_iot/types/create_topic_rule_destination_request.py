"""Generated from Smithy shape ``com.amazonaws.iot#CreateTopicRuleDestinationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.topic_rule_destination_configuration


class CreateTopicRuleDestinationRequest(TypedDict, closed=True):
    destination_configuration: "capo_iot.types.topic_rule_destination_configuration.TopicRuleDestinationConfiguration"
    """<p>The topic rule destination configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateTopicRuleDestinationRequest) -> dict:
    out: dict = {}
    import capo_iot.types.topic_rule_destination_configuration

    out["destinationConfiguration"] = (
        capo_iot.types.topic_rule_destination_configuration._serialize_json(
            value["destination_configuration"]
        )
    )
    return out
