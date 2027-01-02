"""Generated from Smithy shape ``com.amazonaws.rds#OptionGroupsList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.option_group

OptionGroupsList: TypeAlias = list["capo_rds.types.option_group.OptionGroup"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> OptionGroupsList:
    import capo_rds.types.option_group

    out: OptionGroupsList = []
    for child in el.findall("OptionGroup"):
        out.append(capo_rds.types.option_group._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> OptionGroupsList:
    import capo_rds.types.option_group

    out: OptionGroupsList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.option_group._deserialize_query(child))
    return out


def _redact_sensitive(value: OptionGroupsList) -> list[Any]:
    import capo_rds.types.option_group

    return [capo_rds.types.option_group._redact_sensitive(item) for item in value]
