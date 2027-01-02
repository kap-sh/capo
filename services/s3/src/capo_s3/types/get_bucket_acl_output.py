"""Generated from Smithy shape ``com.amazonaws.s3#GetBucketAclOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.grants
    import capo_s3.types.owner


class GetBucketAclOutput(TypedDict, closed=True):
    owner: NotRequired["capo_s3.types.owner.Owner"]
    """<p>Container for the bucket owner's ID.</p>"""
    grants: NotRequired["capo_s3.types.grants.Grants"]
    """<p>A list of grants.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetBucketAclOutput:
    out: GetBucketAclOutput = {}  # type: ignore[typeddict-item]
    child_owner = el.find("Owner")
    if child_owner is not None:
        import capo_s3.types.owner

        out["owner"] = capo_s3.types.owner._deserialize_xml(child_owner)
    child_grants = el.find("AccessControlList")
    if child_grants is not None:
        import capo_s3.types.grants

        out["grants"] = capo_s3.types.grants._deserialize_xml(child_grants)
    return out
