"""Generated from Smithy shape ``com.amazonaws.iot#DescribeBillingGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.billing_group_arn
    import capo_iot.types.billing_group_id
    import capo_iot.types.billing_group_metadata
    import capo_iot.types.billing_group_name
    import capo_iot.types.billing_group_properties
    import capo_iot.types.version


class DescribeBillingGroupResponse(TypedDict, closed=True):
    billing_group_name: NotRequired[
        "capo_iot.types.billing_group_name.BillingGroupName"
    ]
    """<p>The name of the billing group.</p>"""
    billing_group_id: NotRequired["capo_iot.types.billing_group_id.BillingGroupId"]
    """<p>The ID of the billing group.</p>"""
    billing_group_arn: NotRequired["capo_iot.types.billing_group_arn.BillingGroupArn"]
    """<p>The ARN of the billing group.</p>"""
    version: "capo_iot.types.version.Version"
    """<p>The version of the billing group.</p>"""
    billing_group_properties: NotRequired[
        "capo_iot.types.billing_group_properties.BillingGroupProperties"
    ]
    """<p>The properties of the billing group.</p>"""
    billing_group_metadata: NotRequired[
        "capo_iot.types.billing_group_metadata.BillingGroupMetadata"
    ]
    """<p>Additional information about the billing group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeBillingGroupResponse:
    out: DescribeBillingGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("billingGroupName") is not None:
        out["billing_group_name"] = data["billingGroupName"]
    if data.get("billingGroupId") is not None:
        out["billing_group_id"] = data["billingGroupId"]
    if data.get("billingGroupArn") is not None:
        out["billing_group_arn"] = data["billingGroupArn"]
    if data.get("version") is not None:
        out["version"] = data["version"]
    else:
        out["version"] = 0
    if data.get("billingGroupProperties") is not None:
        import capo_iot.types.billing_group_properties

        out["billing_group_properties"] = (
            capo_iot.types.billing_group_properties._deserialize_json(
                data["billingGroupProperties"]
            )
        )
    if data.get("billingGroupMetadata") is not None:
        import capo_iot.types.billing_group_metadata

        out["billing_group_metadata"] = (
            capo_iot.types.billing_group_metadata._deserialize_json(
                data["billingGroupMetadata"]
            )
        )
    return out
