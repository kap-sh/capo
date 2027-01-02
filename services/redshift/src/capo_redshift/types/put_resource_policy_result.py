"""Generated from Smithy shape ``com.amazonaws.redshift#PutResourcePolicyResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.resource_policy


class PutResourcePolicyResult(TypedDict, closed=True):
    resource_policy: NotRequired["capo_redshift.types.resource_policy.ResourcePolicy"]
    """<p>The content of the updated resource policy.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> PutResourcePolicyResult:
    out: PutResourcePolicyResult = {}  # type: ignore[typeddict-item]
    child_resource_policy = el.find("ResourcePolicy")
    if child_resource_policy is not None:
        import capo_redshift.types.resource_policy

        out["resource_policy"] = capo_redshift.types.resource_policy._deserialize_query(
            child_resource_policy
        )
    return out
