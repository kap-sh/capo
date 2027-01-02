"""Generated from Smithy shape ``com.amazonaws.cloudformation#ResourceTypeFilters``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.resource_type_filter

ResourceTypeFilters: TypeAlias = list[
    "capo_cloudformation.types.resource_type_filter.ResourceTypeFilter"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: ResourceTypeFilters, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.member.{n}", str(item)))


def _deserialize_query(el: Element) -> ResourceTypeFilters:
    out: ResourceTypeFilters = []
    for child in el.findall("member"):
        out.append(str(child.text or ""))
    return out


def _serialize_query_flat(
    value: ResourceTypeFilters, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))


def _deserialize_query_flat(parent: Element, tag: str) -> ResourceTypeFilters:
    out: ResourceTypeFilters = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
