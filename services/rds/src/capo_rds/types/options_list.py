"""Generated from Smithy shape ``com.amazonaws.rds#OptionsList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.option

OptionsList: TypeAlias = list["capo_rds.types.option.Option"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> OptionsList:
    import capo_rds.types.option

    out: OptionsList = []
    for child in el.findall("Option"):
        out.append(capo_rds.types.option._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> OptionsList:
    import capo_rds.types.option

    out: OptionsList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.option._deserialize_query(child))
    return out


def _redact_sensitive(value: OptionsList) -> list[Any]:
    import capo_rds.types.option

    return [capo_rds.types.option._redact_sensitive(item) for item in value]
