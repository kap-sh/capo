"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#AvailabilityZones``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_load_balancing._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.availability_zone

AvailabilityZones: TypeAlias = list[
    "capo_elastic_load_balancing.types.availability_zone.AvailabilityZone"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: AvailabilityZones, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.member.{n}", str(item)))


def _deserialize_query(el: Element) -> AvailabilityZones:
    out: AvailabilityZones = []
    for child in el.findall("member"):
        out.append(str(child.text or ""))
    return out


def _serialize_query_flat(
    value: AvailabilityZones, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))


def _deserialize_query_flat(parent: Element, tag: str) -> AvailabilityZones:
    out: AvailabilityZones = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
