"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#ExpressionFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.string_list


class ExpressionFilter(TypedDict, closed=True):
    key: NotRequired["str"]
    """<p> The key or attribute to filter on. </p>"""
    match_options: NotRequired[
        "capo_bcm_pricing_calculator.types.string_list.StringList"
    ]
    """<p> The match options for the filter (e.g., equals, contains). </p>"""
    values: NotRequired["capo_bcm_pricing_calculator.types.string_list.StringList"]
    """<p> The values to match against. </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ExpressionFilter) -> dict:
    out: dict = {}
    if "key" in value:
        out["key"] = value["key"]
    if "match_options" in value:
        import capo_bcm_pricing_calculator.types.string_list

        out["matchOptions"] = (
            capo_bcm_pricing_calculator.types.string_list._serialize_aws_json_1_0(
                value["match_options"]
            )
        )
    if "values" in value:
        import capo_bcm_pricing_calculator.types.string_list

        out["values"] = (
            capo_bcm_pricing_calculator.types.string_list._serialize_aws_json_1_0(
                value["values"]
            )
        )
    return out


def _deserialize_aws_json_1_0(data: dict) -> ExpressionFilter:
    out: ExpressionFilter = {}  # type: ignore[typeddict-item]
    if data.get("key") is not None:
        out["key"] = data["key"]
    if data.get("matchOptions") is not None:
        import capo_bcm_pricing_calculator.types.string_list

        out["match_options"] = (
            capo_bcm_pricing_calculator.types.string_list._deserialize_aws_json_1_0(
                data["matchOptions"]
            )
        )
    if data.get("values") is not None:
        import capo_bcm_pricing_calculator.types.string_list

        out["values"] = (
            capo_bcm_pricing_calculator.types.string_list._deserialize_aws_json_1_0(
                data["values"]
            )
        )
    return out
