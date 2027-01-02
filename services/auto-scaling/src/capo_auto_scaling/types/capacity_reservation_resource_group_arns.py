"""Generated from Smithy shape ``com.amazonaws.autoscaling#CapacityReservationResourceGroupArns``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_auto_scaling._protocol.xml import Element

if TYPE_CHECKING:
    import capo_auto_scaling.types.resource_name

CapacityReservationResourceGroupArns: TypeAlias = list[
    "capo_auto_scaling.types.resource_name.ResourceName"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: CapacityReservationResourceGroupArns,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.member.{n}", str(item)))


def _deserialize_query(el: Element) -> CapacityReservationResourceGroupArns:
    out: CapacityReservationResourceGroupArns = []
    for child in el.findall("member"):
        out.append(str(child.text or ""))
    return out


def _serialize_query_flat(
    value: CapacityReservationResourceGroupArns,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))


def _deserialize_query_flat(
    parent: Element, tag: str
) -> CapacityReservationResourceGroupArns:
    out: CapacityReservationResourceGroupArns = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
