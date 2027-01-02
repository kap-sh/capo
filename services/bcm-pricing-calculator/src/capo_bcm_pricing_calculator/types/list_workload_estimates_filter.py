"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#ListWorkloadEstimatesFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.list_workload_estimates_filter_name
    import capo_bcm_pricing_calculator.types.list_workload_estimates_filter_values
    import capo_bcm_pricing_calculator.types.match_option


class ListWorkloadEstimatesFilter(TypedDict, closed=True):
    name: "capo_bcm_pricing_calculator.types.list_workload_estimates_filter_name.ListWorkloadEstimatesFilterName"
    """<p> The name of the filter attribute. </p>"""
    values: "capo_bcm_pricing_calculator.types.list_workload_estimates_filter_values.ListWorkloadEstimatesFilterValues"
    """<p> The values to filter by. </p>"""
    match_option: NotRequired[
        "capo_bcm_pricing_calculator.types.match_option.MatchOption"
    ]
    """<p> The match option for the filter (e.g., equals, contains). </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListWorkloadEstimatesFilter) -> dict:
    out: dict = {}
    import capo_bcm_pricing_calculator.types.list_workload_estimates_filter_name

    out["name"] = (
        capo_bcm_pricing_calculator.types.list_workload_estimates_filter_name._serialize_aws_json_1_0(
            value["name"]
        )
    )
    import capo_bcm_pricing_calculator.types.list_workload_estimates_filter_values

    out["values"] = (
        capo_bcm_pricing_calculator.types.list_workload_estimates_filter_values._serialize_aws_json_1_0(
            value["values"]
        )
    )
    if "match_option" in value:
        import capo_bcm_pricing_calculator.types.match_option

        out["matchOption"] = (
            capo_bcm_pricing_calculator.types.match_option._serialize_aws_json_1_0(
                value["match_option"]
            )
        )
    return out
