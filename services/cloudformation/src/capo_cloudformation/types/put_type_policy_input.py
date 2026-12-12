"""Generated from Smithy shape ``com.amazonaws.cloudformation#PutTypePolicyInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.registry_type
    import capo_cloudformation.types.type_name
    import capo_cloudformation.types.type_policy_document


class PutTypePolicyInput(TypedDict, closed=True):
    type: NotRequired["capo_cloudformation.types.registry_type.RegistryType"]
    """<p>The kind of extension. The only supported value is <code>RESOURCE</code>.</p>"""
    type_name: NotRequired["capo_cloudformation.types.type_name.TypeName"]
    """<p>The name of the private resource type to share, for example <code>MyOrg::Storage::Bucket</code>. The resource type must be registered in the management account in the current Region and must not be deprecated.</p>"""
    policy_document: NotRequired[
        "capo_cloudformation.types.type_policy_document.TypePolicyDocument"
    ]
    """<p>The type policy document, in JSON format, that specifies which accounts in your organization can use the resource type. The document can be up to 8,192 characters.</p> <p>Each statement's <code>Resource</code> must be exactly the unversioned ARN of the resource type, for example <code>arn:aws:cloudformation:us-east-1:123456789012:type/resource/MyOrg-Storage-Bucket</code>, with no version ID and no trailing wildcard. For the full list of policy requirements, see <a>PutTypePolicy</a>.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: PutTypePolicyInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "type" in value:
        import capo_cloudformation.types.registry_type

        capo_cloudformation.types.registry_type.serialize_query(
            value["type"], pairs, f"{key_prefix}Type"
        )
    if "type_name" in value:
        pairs.append((f"{key_prefix}TypeName", str(value["type_name"])))
    if "policy_document" in value:
        pairs.append((f"{key_prefix}PolicyDocument", str(value["policy_document"])))


def deserialize_query(el: Element) -> PutTypePolicyInput:
    out: PutTypePolicyInput = {}  # type: ignore[typeddict-item]
    child_type = el.find("Type")
    if child_type is not None:
        import capo_cloudformation.types.registry_type

        out["type"] = capo_cloudformation.types.registry_type.deserialize_query(
            child_type
        )
    child_type_name = el.find("TypeName")
    if child_type_name is not None:
        out["type_name"] = str(child_type_name.text or "")
    child_policy_document = el.find("PolicyDocument")
    if child_policy_document is not None:
        out["policy_document"] = str(child_policy_document.text or "")
    return out
