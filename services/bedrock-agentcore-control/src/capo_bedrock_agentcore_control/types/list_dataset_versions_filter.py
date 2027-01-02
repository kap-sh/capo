"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#ListDatasetVersionsFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.example_count_by_field_condition_list


class ListDatasetVersionsFilter(TypedDict, closed=True):
    example_count_by_field: NotRequired[
        "capo_bedrock_agentcore_control.types.example_count_by_field_condition_list.ExampleCountByFieldConditionList"
    ]
    """<p> Returns only versions whose example counts meet at least one of these conditions. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListDatasetVersionsFilter) -> dict:
    out: dict = {}
    if "example_count_by_field" in value:
        import capo_bedrock_agentcore_control.types.example_count_by_field_condition_list

        out["exampleCountByField"] = (
            capo_bedrock_agentcore_control.types.example_count_by_field_condition_list._serialize_json(
                value["example_count_by_field"]
            )
        )
    return out
