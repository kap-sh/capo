"""Generated from Smithy shape ``com.amazonaws.ses#SendDataPointList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ses._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ses.types.send_data_point

SendDataPointList: TypeAlias = list["capo_ses.types.send_data_point.SendDataPoint"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> SendDataPointList:
    import capo_ses.types.send_data_point

    out: SendDataPointList = []
    for child in el.findall("member"):
        out.append(capo_ses.types.send_data_point._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> SendDataPointList:
    import capo_ses.types.send_data_point

    out: SendDataPointList = []
    for child in parent.findall(tag):
        out.append(capo_ses.types.send_data_point._deserialize_query(child))
    return out
