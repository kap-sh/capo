"""Generated from Smithy shape ``com.amazonaws.elasticache#AvailabilityZonesList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.string

AvailabilityZonesList: TypeAlias = list["capo_elasticache.types.string.String"]


# --- awsQuery ser/de ---
def _serialize_query(
    value: AvailabilityZonesList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.AvailabilityZone.{n}", str(item)))


def _deserialize_query(el: Element) -> AvailabilityZonesList:
    out: AvailabilityZonesList = []
    for child in el.findall("AvailabilityZone"):
        out.append(str(child.text or ""))
    return out


def _serialize_query_flat(
    value: AvailabilityZonesList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))


def _deserialize_query_flat(parent: Element, tag: str) -> AvailabilityZonesList:
    out: AvailabilityZonesList = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
