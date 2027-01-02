"""Generated from Smithy shape ``com.amazonaws.iam#keyDefinitionListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.context_provider_key_definition

keyDefinitionListType: TypeAlias = list[
    "capo_iam.types.context_provider_key_definition.ContextProviderKeyDefinition"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: keyDefinitionListType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_iam.types.context_provider_key_definition

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_iam.types.context_provider_key_definition._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _deserialize_query(el: Element) -> keyDefinitionListType:
    import capo_iam.types.context_provider_key_definition

    out: keyDefinitionListType = []
    for child in el.findall("member"):
        out.append(
            capo_iam.types.context_provider_key_definition._deserialize_query(child)
        )
    return out


def _serialize_query_flat(
    value: keyDefinitionListType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_iam.types.context_provider_key_definition

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_iam.types.context_provider_key_definition._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )


def _deserialize_query_flat(parent: Element, tag: str) -> keyDefinitionListType:
    import capo_iam.types.context_provider_key_definition

    out: keyDefinitionListType = []
    for child in parent.findall(tag):
        out.append(
            capo_iam.types.context_provider_key_definition._deserialize_query(child)
        )
    return out
