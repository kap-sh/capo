"""Generated from Smithy shape ``com.amazonaws.cloudformation#DeleteTypePolicyInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudformation.types.registry_type
    import capo_cloudformation.types.type_name


class DeleteTypePolicyInput(TypedDict, closed=True):
    type: NotRequired["capo_cloudformation.types.registry_type.RegistryType"]
    """<p>The kind of extension. The only supported value is <code>RESOURCE</code>.</p>"""
    type_name: NotRequired["capo_cloudformation.types.type_name.TypeName"]
    """<p>The name of the private resource type whose type policy you want to delete, for example <code>MyOrg::Storage::Bucket</code>.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteTypePolicyInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "type" in value:
        import capo_cloudformation.types.registry_type

        capo_cloudformation.types.registry_type._serialize_query(
            value["type"], pairs, f"{key_prefix}Type"
        )
    if "type_name" in value:
        pairs.append((f"{key_prefix}TypeName", str(value["type_name"])))
