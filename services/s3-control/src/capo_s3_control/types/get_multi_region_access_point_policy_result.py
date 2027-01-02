"""Generated from Smithy shape ``com.amazonaws.s3control#GetMultiRegionAccessPointPolicyResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.multi_region_access_point_policy_document


class GetMultiRegionAccessPointPolicyResult(TypedDict, closed=True):
    policy: NotRequired[
        "capo_s3_control.types.multi_region_access_point_policy_document.MultiRegionAccessPointPolicyDocument"
    ]
    """<p>The policy associated with the specified Multi-Region Access Point.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetMultiRegionAccessPointPolicyResult:
    out: GetMultiRegionAccessPointPolicyResult = {}  # type: ignore[typeddict-item]
    child_policy = el.find("Policy")
    if child_policy is not None:
        import capo_s3_control.types.multi_region_access_point_policy_document

        out["policy"] = (
            capo_s3_control.types.multi_region_access_point_policy_document._deserialize_xml(
                child_policy
            )
        )
    return out
