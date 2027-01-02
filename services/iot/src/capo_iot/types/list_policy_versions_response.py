"""Generated from Smithy shape ``com.amazonaws.iot#ListPolicyVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.policy_versions


class ListPolicyVersionsResponse(TypedDict, closed=True):
    policy_versions: NotRequired["capo_iot.types.policy_versions.PolicyVersions"]
    """<p>The policy versions.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListPolicyVersionsResponse:
    out: ListPolicyVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("policyVersions") is not None:
        import capo_iot.types.policy_versions

        out["policy_versions"] = capo_iot.types.policy_versions._deserialize_json(
            data["policyVersions"]
        )
    return out
