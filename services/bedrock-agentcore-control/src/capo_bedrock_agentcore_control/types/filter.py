"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#Filter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.filter_operator
    import capo_bedrock_agentcore_control.types.filter_value


class Filter(TypedDict, closed=True):
    key: "str"
    """<p> The key or field name to filter on within the agent trace data. </p>"""
    operator: "capo_bedrock_agentcore_control.types.filter_operator.FilterOperator"
    """<p> The comparison operator to use for filtering. </p>"""
    value: "capo_bedrock_agentcore_control.types.filter_value.FilterValue"
    """<p> The value to compare against using the specified operator. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Filter) -> dict:
    out: dict = {}
    out["key"] = value["key"]
    import capo_bedrock_agentcore_control.types.filter_operator

    out["operator"] = (
        capo_bedrock_agentcore_control.types.filter_operator._serialize_json(
            value["operator"]
        )
    )
    import capo_bedrock_agentcore_control.types.filter_value

    out["value"] = capo_bedrock_agentcore_control.types.filter_value._serialize_json(
        value["value"]
    )
    return out


def _deserialize_json(data: dict) -> Filter:
    out: Filter = {}  # type: ignore[typeddict-item]
    if data.get("key") is not None:
        out["key"] = data["key"]
    else:
        out["key"] = ""
    if data.get("operator") is not None:
        import capo_bedrock_agentcore_control.types.filter_operator

        out["operator"] = (
            capo_bedrock_agentcore_control.types.filter_operator._deserialize_json(
                data["operator"]
            )
        )
    else:
        import typing

        out["operator"] = typing.cast(
            "capo_bedrock_agentcore_control.types.filter_operator.FilterOperator", ""
        )
    if data.get("value") is not None:
        import capo_bedrock_agentcore_control.types.filter_value

        out["value"] = (
            capo_bedrock_agentcore_control.types.filter_value._deserialize_json(
                data["value"]
            )
        )
    else:
        out["value"] = {"$unknown": {"name": ""}}
    return out
