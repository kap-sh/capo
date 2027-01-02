"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#AggregationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.aggregatable_field_list


class AggregationRequest(TypedDict, closed=True):
    group_by: "capo_partnercentral_selling.types.aggregatable_field_list.AggregatableFieldList"
    """<p>The field to group the customer accounts by. Specify one field.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AggregationRequest) -> dict:
    out: dict = {}
    import capo_partnercentral_selling.types.aggregatable_field_list

    out["GroupBy"] = (
        capo_partnercentral_selling.types.aggregatable_field_list._serialize_aws_json_1_0(
            value["group_by"]
        )
    )
    return out
