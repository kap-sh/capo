"""Generated from Smithy shape ``com.amazonaws.pricing#GetAttributeValuesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pricing.types.attribute_value_list
    import capo_pricing.types.string


class GetAttributeValuesResponse(TypedDict, closed=True):
    attribute_values: NotRequired[
        "capo_pricing.types.attribute_value_list.AttributeValueList"
    ]
    """<p>The list of values for an attribute. For example, <code>Throughput Optimized HDD</code> and <code>Provisioned IOPS</code> are two available values for the <code>AmazonEC2</code> <code>volumeType</code>.</p>"""
    next_token: NotRequired["capo_pricing.types.string.String"]
    """<p>The pagination token that indicates the next set of results to retrieve.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetAttributeValuesResponse:
    out: GetAttributeValuesResponse = {}  # type: ignore[typeddict-item]
    if data.get("AttributeValues") is not None:
        import capo_pricing.types.attribute_value_list

        out["attribute_values"] = (
            capo_pricing.types.attribute_value_list._deserialize_aws_json_1_1(
                data["AttributeValues"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
