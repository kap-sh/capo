"""Generated from Smithy shape ``com.amazonaws.costexplorer#DimensionValuesWithAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.attributes
    import capo_cost_explorer.types.value


class DimensionValuesWithAttributes(TypedDict, closed=True):
    value: NotRequired["capo_cost_explorer.types.value.Value"]
    """<p>The value of a dimension with a specific attribute.</p>"""
    attributes: NotRequired["capo_cost_explorer.types.attributes.Attributes"]
    """<p>The attribute that applies to a specific <code>Dimension</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DimensionValuesWithAttributes:
    out: DimensionValuesWithAttributes = {}  # type: ignore[typeddict-item]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    if data.get("Attributes") is not None:
        import capo_cost_explorer.types.attributes

        out["attributes"] = (
            capo_cost_explorer.types.attributes._deserialize_aws_json_1_1(
                data["Attributes"]
            )
        )
    return out
