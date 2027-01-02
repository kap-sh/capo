"""Generated from Smithy shape ``com.amazonaws.cloudformation#Capabilities``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.capability

Capabilities: TypeAlias = list["capo_cloudformation.types.capability.Capability"]


# --- awsQuery ser/de ---
def _serialize_query(
    value: Capabilities, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_cloudformation.types.capability

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_cloudformation.types.capability._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _deserialize_query(el: Element) -> Capabilities:
    import capo_cloudformation.types.capability

    out: Capabilities = []
    for child in el.findall("member"):
        out.append(capo_cloudformation.types.capability._deserialize_query(child))
    return out


def _serialize_query_flat(
    value: Capabilities, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_cloudformation.types.capability

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_cloudformation.types.capability._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )


def _deserialize_query_flat(parent: Element, tag: str) -> Capabilities:
    import capo_cloudformation.types.capability

    out: Capabilities = []
    for child in parent.findall(tag):
        out.append(capo_cloudformation.types.capability._deserialize_query(child))
    return out
