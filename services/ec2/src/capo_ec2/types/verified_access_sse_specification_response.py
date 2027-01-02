"""Generated from Smithy shape ``com.amazonaws.ec2#VerifiedAccessSseSpecificationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.kms_key_arn


class VerifiedAccessSseSpecificationResponse(TypedDict, closed=True):
    customer_managed_key_enabled: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether customer managed KMS keys are in use for server side encryption.</p> <p>Valid values: <code>True</code> | <code>False</code> </p>"""
    kms_key_arn: NotRequired["capo_ec2.types.kms_key_arn.KmsKeyArn"]
    """<p>The ARN of the KMS key.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VerifiedAccessSseSpecificationResponse:
    out: VerifiedAccessSseSpecificationResponse = {}  # type: ignore[typeddict-item]
    child_customer_managed_key_enabled = el.find("customerManagedKeyEnabled")
    if child_customer_managed_key_enabled is not None:
        out["customer_managed_key_enabled"] = (
            child_customer_managed_key_enabled.text or ""
        ).lower() == "true"
    child_kms_key_arn = el.find("kmsKeyArn")
    if child_kms_key_arn is not None:
        out["kms_key_arn"] = str(child_kms_key_arn.text or "")
    return out
