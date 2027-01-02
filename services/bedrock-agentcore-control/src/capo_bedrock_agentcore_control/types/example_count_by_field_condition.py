"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#ExampleCountByFieldCondition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.example_field_list


class ExampleCountByFieldCondition(TypedDict, closed=True):
    any_of: NotRequired[
        "capo_bedrock_agentcore_control.types.example_field_list.ExampleFieldList"
    ]
    """<p> The fields to count. An example counts if it has at least one of these fields. Required. </p>"""
    min: NotRequired["int"]
    """<p> The minimum count, inclusive. </p>"""
    max: NotRequired["int"]
    """<p> The maximum count, inclusive. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ExampleCountByFieldCondition) -> dict:
    out: dict = {}
    if "any_of" in value:
        import capo_bedrock_agentcore_control.types.example_field_list

        out["anyOf"] = (
            capo_bedrock_agentcore_control.types.example_field_list._serialize_json(
                value["any_of"]
            )
        )
    if "min" in value:
        out["min"] = value["min"]
    if "max" in value:
        out["max"] = value["max"]
    return out
