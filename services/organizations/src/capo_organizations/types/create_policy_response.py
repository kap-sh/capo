"""Generated from Smithy shape ``com.amazonaws.organizations#CreatePolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_organizations.types.policy


class CreatePolicyResponse(TypedDict, closed=True):
    policy: NotRequired["capo_organizations.types.policy.Policy"]
    """<p>A structure that contains details about the newly created policy.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreatePolicyResponse:
    out: CreatePolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("Policy") is not None:
        import capo_organizations.types.policy

        out["policy"] = capo_organizations.types.policy._deserialize_aws_json_1_1(
            data["Policy"]
        )
    return out
