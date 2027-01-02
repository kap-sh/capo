"""Generated from Smithy shape ``com.amazonaws.signin#GetResourcePolicyOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_signin.errors import DeserializationError

if TYPE_CHECKING:
    import capo_signin.types.signin_resource_based_policy


class GetResourcePolicyOutput(TypedDict, closed=True):
    signin_resource_based_policy: (
        "capo_signin.types.signin_resource_based_policy.SigninResourceBasedPolicy"
    )
    """The account's SignIn resource-based policy"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetResourcePolicyOutput:
    out: GetResourcePolicyOutput = {}  # type: ignore[typeddict-item]
    if data.get("signinResourceBasedPolicy") is not None:
        import capo_signin.types.signin_resource_based_policy

        out["signin_resource_based_policy"] = (
            capo_signin.types.signin_resource_based_policy._deserialize_json(
                data["signinResourceBasedPolicy"]
            )
        )
    else:
        raise DeserializationError(
            "GetResourcePolicyOutput.signin_resource_based_policy required"
        )
    return out
