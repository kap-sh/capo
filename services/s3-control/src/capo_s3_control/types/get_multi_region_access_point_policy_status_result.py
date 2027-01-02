"""Generated from Smithy shape ``com.amazonaws.s3control#GetMultiRegionAccessPointPolicyStatusResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.policy_status


class GetMultiRegionAccessPointPolicyStatusResult(TypedDict, closed=True):
    established: NotRequired["capo_s3_control.types.policy_status.PolicyStatus"]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetMultiRegionAccessPointPolicyStatusResult:
    out: GetMultiRegionAccessPointPolicyStatusResult = {}  # type: ignore[typeddict-item]
    child_established = el.find("Established")
    if child_established is not None:
        import capo_s3_control.types.policy_status

        out["established"] = capo_s3_control.types.policy_status._deserialize_xml(
            child_established
        )
    return out
