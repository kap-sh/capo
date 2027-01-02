"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#InlineExamplesSource``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.dataset_example_list


class InlineExamplesSource(TypedDict, closed=True):
    examples: (
        "capo_bedrock_agentcore_control.types.dataset_example_list.DatasetExampleList"
    )
    """<p> Examples to add. Each example is assigned an auto-generated UUID. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: InlineExamplesSource) -> dict:
    out: dict = {}
    import capo_bedrock_agentcore_control.types.dataset_example_list

    out["examples"] = (
        capo_bedrock_agentcore_control.types.dataset_example_list._serialize_json(
            value["examples"]
        )
    )
    return out


def _redact_sensitive(value: InlineExamplesSource) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "examples" in value:
        import capo_bedrock_agentcore_control.types.dataset_example_list

        out["examples"] = (
            capo_bedrock_agentcore_control.types.dataset_example_list._redact_sensitive(
                value["examples"]
            )
        )
    return out
