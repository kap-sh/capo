"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#StringListValidation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.allowed_string_list_values_list


class StringListValidation(TypedDict, closed=True):
    allowed_values: NotRequired[
        "capo_bedrock_agentcore_control.types.allowed_string_list_values_list.AllowedStringListValuesList"
    ]
    """<p>Allowed values for items in this STRINGLIST field.</p>"""
    max_items: NotRequired["int"]
    """<p>Maximum number of items in the string list.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StringListValidation) -> dict:
    out: dict = {}
    if "allowed_values" in value:
        import capo_bedrock_agentcore_control.types.allowed_string_list_values_list

        out["allowedValues"] = (
            capo_bedrock_agentcore_control.types.allowed_string_list_values_list._serialize_json(
                value["allowed_values"]
            )
        )
    if "max_items" in value:
        out["maxItems"] = value["max_items"]
    return out


def _deserialize_json(data: dict) -> StringListValidation:
    out: StringListValidation = {}  # type: ignore[typeddict-item]
    if data.get("allowedValues") is not None:
        import capo_bedrock_agentcore_control.types.allowed_string_list_values_list

        out["allowed_values"] = (
            capo_bedrock_agentcore_control.types.allowed_string_list_values_list._deserialize_json(
                data["allowedValues"]
            )
        )
    if data.get("maxItems") is not None:
        out["max_items"] = data["maxItems"]
    return out
