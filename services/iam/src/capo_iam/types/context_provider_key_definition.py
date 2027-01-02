"""Generated from Smithy shape ``com.amazonaws.iam#ContextProviderKeyDefinition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.context_provider_source_key_type
    import capo_iam.types.context_provider_target_key_type


class ContextProviderKeyDefinition(TypedDict, closed=True):
    source_key: (
        "capo_iam.types.context_provider_source_key_type.contextProviderSourceKeyType"
    )
    """<p>The key in the external identity provider's assertion or token to read the value from.</p> <p>The key can contain only ASCII letters (A-Z, a-z), numbers (0-9), single spaces, and the following characters: <code>_ . : / = + - @ #</code>. It can't start or end with a space or contain two spaces in a row.</p>"""
    target_key: NotRequired[
        "capo_iam.types.context_provider_target_key_type.contextProviderTargetKeyType"
    ]
    """<p>The trusted context key to map the source value into.</p> <p>The key can contain only ASCII letters (A-Z, a-z), numbers (0-9), single spaces, and the following characters: <code>_ . : / = + - @ #</code>. It can't start or end with a space or contain two spaces in a row.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ContextProviderKeyDefinition, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}SourceKey", str(value["source_key"])))
    if "target_key" in value:
        pairs.append((f"{key_prefix}TargetKey", str(value["target_key"])))


def _deserialize_query(el: Element) -> ContextProviderKeyDefinition:
    out: ContextProviderKeyDefinition = {}  # type: ignore[typeddict-item]
    child_source_key = el.find("SourceKey")
    if child_source_key is not None:
        out["source_key"] = str(child_source_key.text or "")
    else:
        out["source_key"] = ""
    child_target_key = el.find("TargetKey")
    if child_target_key is not None:
        out["target_key"] = str(child_target_key.text or "")
    return out
