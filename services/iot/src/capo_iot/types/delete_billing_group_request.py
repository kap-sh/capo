"""Generated from Smithy shape ``com.amazonaws.iot#DeleteBillingGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.billing_group_name
    import capo_iot.types.optional_version


class DeleteBillingGroupRequest(TypedDict, closed=True):
    billing_group_name: "capo_iot.types.billing_group_name.BillingGroupName"
    """<p>The name of the billing group.</p>"""
    expected_version: NotRequired["capo_iot.types.optional_version.OptionalVersion"]
    """<p>The expected version of the billing group. If the version of the billing group does not match the expected version specified in the request, the <code>DeleteBillingGroup</code> request is rejected with a <code>VersionConflictException</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteBillingGroupRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteBillingGroupRequest:
    out: DeleteBillingGroupRequest = {}  # type: ignore[typeddict-item]
    if data.get("billingGroupName") is not None:
        out["billing_group_name"] = data["billingGroupName"]
    else:
        out["billing_group_name"] = ""
    if data.get("expectedVersion") is not None:
        out["expected_version"] = data["expectedVersion"]
    return out
