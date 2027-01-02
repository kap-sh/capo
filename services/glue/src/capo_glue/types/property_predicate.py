"""Generated from Smithy shape ``com.amazonaws.glue#PropertyPredicate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.comparator
    import capo_glue.types.value_string


class PropertyPredicate(TypedDict, closed=True):
    key: NotRequired["capo_glue.types.value_string.ValueString"]
    """<p>The key of the property.</p>"""
    value: NotRequired["capo_glue.types.value_string.ValueString"]
    """<p>The value of the property.</p>"""
    comparator: NotRequired["capo_glue.types.comparator.Comparator"]
    """<p>The comparator used to compare this property to others.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PropertyPredicate) -> dict:
    out: dict = {}
    if "key" in value:
        out["Key"] = value["key"]
    if "value" in value:
        out["Value"] = value["value"]
    if "comparator" in value:
        import capo_glue.types.comparator

        out["Comparator"] = capo_glue.types.comparator._serialize_aws_json_1_1(
            value["comparator"]
        )
    return out
