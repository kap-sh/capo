"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#Causes``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.cause

Causes: TypeAlias = list["capo_elastic_beanstalk.types.cause.Cause"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> Causes:
    out: Causes = []
    for child in el.findall("member"):
        out.append(str(child.text or ""))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> Causes:
    out: Causes = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
