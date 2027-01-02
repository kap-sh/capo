"""Generated from Smithy shape ``com.amazonaws.cloudformation#DeactivateTypeInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudformation.types.private_type_arn
    import capo_cloudformation.types.third_party_type
    import capo_cloudformation.types.type_name


class DeactivateTypeInput(TypedDict, closed=True):
    type_name: NotRequired["capo_cloudformation.types.type_name.TypeName"]
    """<p>The type name of the extension in this account and Region. If you specified a type name alias when enabling the extension, use the type name alias.</p> <p>Conditional: You must specify either <code>Arn</code>, or <code>TypeName</code> and <code>Type</code>.</p>"""
    type: NotRequired["capo_cloudformation.types.third_party_type.ThirdPartyType"]
    """<p>The extension type.</p> <p>Conditional: You must specify either <code>Arn</code>, or <code>TypeName</code> and <code>Type</code>.</p>"""
    arn: NotRequired["capo_cloudformation.types.private_type_arn.PrivateTypeArn"]
    """<p>The Amazon Resource Name (ARN) for the extension in this account and Region.</p> <p>Conditional: You must specify either <code>Arn</code>, or <code>TypeName</code> and <code>Type</code>.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeactivateTypeInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "type_name" in value:
        pairs.append((f"{key_prefix}TypeName", str(value["type_name"])))
    if "type" in value:
        import capo_cloudformation.types.third_party_type

        capo_cloudformation.types.third_party_type._serialize_query(
            value["type"], pairs, f"{key_prefix}Type"
        )
    if "arn" in value:
        pairs.append((f"{key_prefix}Arn", str(value["arn"])))
