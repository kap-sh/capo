"""Generated from Smithy shape ``com.amazonaws.s3control#JobFailureList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.job_failure

JobFailureList: TypeAlias = list["capo_s3_control.types.job_failure.JobFailure"]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> JobFailureList:
    import capo_s3_control.types.job_failure

    out: JobFailureList = []
    for child in el.findall("member"):
        out.append(capo_s3_control.types.job_failure._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> JobFailureList:
    import capo_s3_control.types.job_failure

    out: JobFailureList = []
    for child in parent.findall(tag):
        out.append(capo_s3_control.types.job_failure._deserialize_xml(child))
    return out
