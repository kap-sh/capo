"""Generated from Smithy shape ``com.amazonaws.ec2#ThroughResourcesStatementList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.through_resources_statement

ThroughResourcesStatementList: TypeAlias = list[
    "capo_ec2.types.through_resources_statement.ThroughResourcesStatement"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ThroughResourcesStatementList:
    import capo_ec2.types.through_resources_statement

    out: ThroughResourcesStatementList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.through_resources_statement._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> ThroughResourcesStatementList:
    import capo_ec2.types.through_resources_statement

    out: ThroughResourcesStatementList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.through_resources_statement._deserialize_ec2_query(child)
        )
    return out
