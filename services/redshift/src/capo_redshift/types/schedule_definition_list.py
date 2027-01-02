"""Generated from Smithy shape ``com.amazonaws.redshift#ScheduleDefinitionList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.string

ScheduleDefinitionList: TypeAlias = list["capo_redshift.types.string.String"]


# --- awsQuery ser/de ---
def _serialize_query(
    value: ScheduleDefinitionList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.ScheduleDefinition.{n}", str(item)))


def _deserialize_query(el: Element) -> ScheduleDefinitionList:
    out: ScheduleDefinitionList = []
    for child in el.findall("ScheduleDefinition"):
        out.append(str(child.text or ""))
    return out


def _serialize_query_flat(
    value: ScheduleDefinitionList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))


def _deserialize_query_flat(parent: Element, tag: str) -> ScheduleDefinitionList:
    out: ScheduleDefinitionList = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
