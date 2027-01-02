"""Generated from Smithy shape ``com.amazonaws.organizations#UpdatePolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_organizations.types.policy


class UpdatePolicyResponse(TypedDict, closed=True):
    policy: NotRequired["capo_organizations.types.policy.Policy"]
    """<p>A structure that contains details about the updated policy, showing the requested changes.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdatePolicyResponse:
    out: UpdatePolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("Policy") is not None:
        import capo_organizations.types.policy

        out["policy"] = capo_organizations.types.policy._deserialize_aws_json_1_1(
            data["Policy"]
        )
    return out
