"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#SolutionStackFileTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.file_type_extension

SolutionStackFileTypeList: TypeAlias = list[
    "capo_elastic_beanstalk.types.file_type_extension.FileTypeExtension"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> SolutionStackFileTypeList:
    out: SolutionStackFileTypeList = []
    for child in el.findall("member"):
        out.append(str(child.text or ""))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> SolutionStackFileTypeList:
    out: SolutionStackFileTypeList = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
