"""Generated from Smithy shape ``com.amazonaws.s3#GetBucketOwnershipControlsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.ownership_controls


class GetBucketOwnershipControlsOutput(TypedDict, closed=True):
    ownership_controls: NotRequired[
        "capo_s3.types.ownership_controls.OwnershipControls"
    ]
    """<p>The <code>OwnershipControls</code> (BucketOwnerEnforced, BucketOwnerPreferred, or ObjectWriter) currently in effect for this Amazon S3 bucket.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetBucketOwnershipControlsOutput:
    out: GetBucketOwnershipControlsOutput = {}  # type: ignore[typeddict-item]
    child_ownership_controls = el.find("OwnershipControls")
    if child_ownership_controls is not None:
        import capo_s3.types.ownership_controls

        out["ownership_controls"] = capo_s3.types.ownership_controls._deserialize_xml(
            child_ownership_controls
        )
    return out
