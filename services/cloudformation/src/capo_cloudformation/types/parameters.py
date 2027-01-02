"""Generated from Smithy shape ``com.amazonaws.cloudformation#Parameters``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.parameter

Parameters: TypeAlias = list["capo_cloudformation.types.parameter.Parameter"]


# --- awsQuery ser/de ---
def _serialize_query(
    value: Parameters, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_cloudformation.types.parameter

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_cloudformation.types.parameter._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _deserialize_query(el: Element) -> Parameters:
    import capo_cloudformation.types.parameter

    out: Parameters = []
    for child in el.findall("member"):
        out.append(capo_cloudformation.types.parameter._deserialize_query(child))
    return out


def _serialize_query_flat(
    value: Parameters, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_cloudformation.types.parameter

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_cloudformation.types.parameter._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )


def _deserialize_query_flat(parent: Element, tag: str) -> Parameters:
    import capo_cloudformation.types.parameter

    out: Parameters = []
    for child in parent.findall(tag):
        out.append(capo_cloudformation.types.parameter._deserialize_query(child))
    return out
