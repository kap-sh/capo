"""Generated from Smithy shape ``com.amazonaws.s3control#JobStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_s3_control._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3_control.types.job_status

JobStatusList: TypeAlias = list["capo_s3_control.types.job_status.JobStatus"]


# --- restXml ser/de ---
def _serialize_xml(value: JobStatusList, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    for item in value:
        import capo_s3_control.types.job_status

        capo_s3_control.types.job_status._serialize_xml(item, el, "member")


def _serialize_xml_flat(value: JobStatusList, parent: Element, tag: str) -> None:
    """Variant for parents with ``@xmlFlattened`` on the referencing member. Items go directly under ``parent``."""
    for item in value:
        import capo_s3_control.types.job_status

        capo_s3_control.types.job_status._serialize_xml(item, parent, tag)
