"""Generated from Smithy shape ``com.amazonaws.cloudformation#GetTypePolicyOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.account_id
    import capo_cloudformation.types.organization_id
    import capo_cloudformation.types.timestamp
    import capo_cloudformation.types.type_policy_document


class GetTypePolicyOutput(TypedDict, closed=True):
    policy_document: NotRequired[
        "capo_cloudformation.types.type_policy_document.TypePolicyDocument"
    ]
    """<p>The type policy document, in JSON format. CloudFormation returns the policy in a normalized form, so key order and whitespace might differ from the document that you specified in <a>PutTypePolicy</a>.</p>"""
    organization_id: NotRequired[
        "capo_cloudformation.types.organization_id.OrganizationId"
    ]
    """<p>The ID of the organization in Organizations that the type policy applies to.</p>"""
    owner_account_id: NotRequired["capo_cloudformation.types.account_id.AccountId"]
    """<p>The ID of the Amazon Web Services account that owns the resource type and the type policy. This is the management account of the organization.</p>"""
    updated_at: NotRequired["capo_cloudformation.types.timestamp.Timestamp"]
    """<p>The date and time when the type policy was created or last updated.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: GetTypePolicyOutput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "policy_document" in value:
        pairs.append((f"{key_prefix}PolicyDocument", str(value["policy_document"])))
    if "organization_id" in value:
        pairs.append((f"{key_prefix}OrganizationId", str(value["organization_id"])))
    if "owner_account_id" in value:
        pairs.append((f"{key_prefix}OwnerAccountId", str(value["owner_account_id"])))
    if "updated_at" in value:
        import capo_cloudformation.types.timestamp

        capo_cloudformation.types.timestamp.serialize_query(
            value["updated_at"], pairs, f"{key_prefix}UpdatedAt"
        )


def deserialize_query(el: Element) -> GetTypePolicyOutput:
    out: GetTypePolicyOutput = {}  # type: ignore[typeddict-item]
    child_policy_document = el.find("PolicyDocument")
    if child_policy_document is not None:
        out["policy_document"] = str(child_policy_document.text or "")
    child_organization_id = el.find("OrganizationId")
    if child_organization_id is not None:
        out["organization_id"] = str(child_organization_id.text or "")
    child_owner_account_id = el.find("OwnerAccountId")
    if child_owner_account_id is not None:
        out["owner_account_id"] = str(child_owner_account_id.text or "")
    child_updated_at = el.find("UpdatedAt")
    if child_updated_at is not None:
        import capo_cloudformation.types.timestamp

        out["updated_at"] = capo_cloudformation.types.timestamp.deserialize_query(
            child_updated_at
        )
    return out
