"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#LoadAverage``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.load_average_value

LoadAverage: TypeAlias = list[
    "capo_elastic_beanstalk.types.load_average_value.LoadAverageValue"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> LoadAverage:
    out: LoadAverage = []
    for child in el.findall("member"):
        out.append(float(child.text or ""))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> LoadAverage:
    out: LoadAverage = []
    for child in parent.findall(tag):
        out.append(float(child.text or ""))
    return out
