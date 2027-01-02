"""Generated from Smithy shape ``com.amazonaws.cloud9#CreateEnvironmentMembershipResult``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloud9.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cloud9.types.environment_member


class CreateEnvironmentMembershipResult(TypedDict, closed=True):
    membership: "capo_cloud9.types.environment_member.EnvironmentMember"
    """<p>Information about the environment member that was added.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateEnvironmentMembershipResult:
    out: CreateEnvironmentMembershipResult = {}  # type: ignore[typeddict-item]
    if data.get("membership") is not None:
        import capo_cloud9.types.environment_member

        out["membership"] = (
            capo_cloud9.types.environment_member._deserialize_aws_json_1_1(
                data["membership"]
            )
        )
    else:
        raise DeserializationError(
            "CreateEnvironmentMembershipResult.membership required"
        )
    return out
