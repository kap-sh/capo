"""Generated from Smithy shape ``com.amazonaws.s3control#JobListDescriptorList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.job_list_descriptor

JobListDescriptorList: TypeAlias = list[
    "capo_s3_control.types.job_list_descriptor.JobListDescriptor"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> JobListDescriptorList:
    import capo_s3_control.types.job_list_descriptor

    out: JobListDescriptorList = []
    for child in el.findall("member"):
        out.append(capo_s3_control.types.job_list_descriptor._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> JobListDescriptorList:
    import capo_s3_control.types.job_list_descriptor

    out: JobListDescriptorList = []
    for child in parent.findall(tag):
        out.append(capo_s3_control.types.job_list_descriptor._deserialize_xml(child))
    return out
