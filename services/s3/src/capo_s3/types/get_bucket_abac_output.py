"""Generated from Smithy shape ``com.amazonaws.s3#GetBucketAbacOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.abac_status


class GetBucketAbacOutput(TypedDict, closed=True):
    abac_status: NotRequired["capo_s3.types.abac_status.AbacStatus"]
    """<p>The ABAC status of the general purpose bucket. </p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetBucketAbacOutput:
    out: GetBucketAbacOutput = {}  # type: ignore[typeddict-item]
    child_abac_status = el.find("AbacStatus")
    if child_abac_status is not None:
        import capo_s3.types.abac_status

        out["abac_status"] = capo_s3.types.abac_status._deserialize_xml(
            child_abac_status
        )
    return out
