"""Generated from Smithy shape ``com.amazonaws.autoscaling#AllowedInstanceTypes``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_auto_scaling._protocol.xml import Element

if TYPE_CHECKING:
    import capo_auto_scaling.types.allowed_instance_type

AllowedInstanceTypes: TypeAlias = list[
    "capo_auto_scaling.types.allowed_instance_type.AllowedInstanceType"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: AllowedInstanceTypes, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.member.{n}", str(item)))


def _deserialize_query(el: Element) -> AllowedInstanceTypes:
    out: AllowedInstanceTypes = []
    for child in el.findall("member"):
        out.append(str(child.text or ""))
    return out


def _serialize_query_flat(
    value: AllowedInstanceTypes, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))


def _deserialize_query_flat(parent: Element, tag: str) -> AllowedInstanceTypes:
    out: AllowedInstanceTypes = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
