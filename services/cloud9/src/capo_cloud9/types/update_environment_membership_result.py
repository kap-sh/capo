"""Generated from Smithy shape ``com.amazonaws.cloud9#UpdateEnvironmentMembershipResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloud9.types.environment_member


class UpdateEnvironmentMembershipResult(TypedDict, closed=True):
    membership: NotRequired["capo_cloud9.types.environment_member.EnvironmentMember"]
    """<p>Information about the environment member whose settings were changed.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateEnvironmentMembershipResult:
    out: UpdateEnvironmentMembershipResult = {}  # type: ignore[typeddict-item]
    if data.get("membership") is not None:
        import capo_cloud9.types.environment_member

        out["membership"] = (
            capo_cloud9.types.environment_member._deserialize_aws_json_1_1(
                data["membership"]
            )
        )
    return out
