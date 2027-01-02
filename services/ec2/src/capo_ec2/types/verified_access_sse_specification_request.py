"""Generated from Smithy shape ``com.amazonaws.ec2#VerifiedAccessSseSpecificationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.kms_key_arn


class VerifiedAccessSseSpecificationRequest(TypedDict, closed=True):
    customer_managed_key_enabled: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p> Enable or disable the use of customer managed KMS keys for server side encryption. </p> <p>Valid values: <code>True</code> | <code>False</code> </p>"""
    kms_key_arn: NotRequired["capo_ec2.types.kms_key_arn.KmsKeyArn"]
    """<p> The ARN of the KMS key. </p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: VerifiedAccessSseSpecificationRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "customer_managed_key_enabled" in value:
        pairs.append(
            (
                f"{key_prefix}CustomerManagedKeyEnabled",
                "true" if value["customer_managed_key_enabled"] else "false",
            )
        )
    if "kms_key_arn" in value:
        pairs.append((f"{key_prefix}KmsKeyArn", str(value["kms_key_arn"])))
