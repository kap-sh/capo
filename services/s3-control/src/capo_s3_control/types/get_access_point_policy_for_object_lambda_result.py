"""Generated from Smithy shape ``com.amazonaws.s3control#GetAccessPointPolicyForObjectLambdaResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.object_lambda_policy


class GetAccessPointPolicyForObjectLambdaResult(TypedDict, closed=True):
    policy: NotRequired["capo_s3_control.types.object_lambda_policy.ObjectLambdaPolicy"]
    """<p>Object Lambda Access Point resource policy document.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetAccessPointPolicyForObjectLambdaResult:
    out: GetAccessPointPolicyForObjectLambdaResult = {}  # type: ignore[typeddict-item]
    child_policy = el.find("Policy")
    if child_policy is not None:
        out["policy"] = str(child_policy.text or "")
    return out
