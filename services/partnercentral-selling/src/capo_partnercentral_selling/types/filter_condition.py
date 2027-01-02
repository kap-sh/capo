"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#FilterCondition``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.filter_value
    import capo_partnercentral_selling.types.filterable_field


class FilterCondition(TypedDict, closed=True):
    key: "capo_partnercentral_selling.types.filterable_field.FilterableField"
    """<p>The field that the condition applies to.</p>"""
    value: "capo_partnercentral_selling.types.filter_value.FilterValue"
    """<p>The value that the condition compares the field against.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: FilterCondition) -> dict:
    out: dict = {}
    import capo_partnercentral_selling.types.filterable_field

    out["Key"] = (
        capo_partnercentral_selling.types.filterable_field._serialize_aws_json_1_0(
            value["key"]
        )
    )
    import capo_partnercentral_selling.types.filter_value

    out["Value"] = (
        capo_partnercentral_selling.types.filter_value._serialize_aws_json_1_0(
            value["value"]
        )
    )
    return out
