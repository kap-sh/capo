"""Generated from Smithy shape ``com.amazonaws.iam#InlinePolicyIdentifierType``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iam.types.attachment_name
    import capo_iam.types.attachment_type
    import capo_iam.types.policy_name_type


class InlinePolicyIdentifierType(TypedDict, closed=True):
    policy_name: "capo_iam.types.policy_name_type.policyNameType"
    """<p>The name of the inline policy.</p>"""
    attachment_type: "capo_iam.types.attachment_type.AttachmentType"
    """<p>The type of IAM entity that the inline policy is attached to.</p>"""
    attachment_name: "capo_iam.types.attachment_name.AttachmentName"
    """<p>The name of the IAM user, group, or role that the inline policy is attached to. Wildcard characters are supported to match multiple entities: use at most one <code>*</code> (matches any sequence of characters, including none), and any number of <code>?</code> (each matches exactly one character).</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: InlinePolicyIdentifierType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}PolicyName", str(value["policy_name"])))
    import capo_iam.types.attachment_type

    capo_iam.types.attachment_type._serialize_query(
        value["attachment_type"], pairs, f"{key_prefix}AttachmentType"
    )
    pairs.append((f"{key_prefix}AttachmentName", str(value["attachment_name"])))
