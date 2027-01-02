"""Generated from Smithy shape ``com.amazonaws.s3control#DescribeJobResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.job_descriptor


class DescribeJobResult(TypedDict, closed=True):
    job: NotRequired["capo_s3_control.types.job_descriptor.JobDescriptor"]
    """<p>Contains the configuration parameters and status for the job specified in the <code>Describe Job</code> request.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> DescribeJobResult:
    out: DescribeJobResult = {}  # type: ignore[typeddict-item]
    child_job = el.find("Job")
    if child_job is not None:
        import capo_s3_control.types.job_descriptor

        out["job"] = capo_s3_control.types.job_descriptor._deserialize_xml(child_job)
    return out
