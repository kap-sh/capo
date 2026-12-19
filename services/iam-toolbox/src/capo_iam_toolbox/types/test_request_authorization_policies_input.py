"""Generated from Smithy shape ``com.amazonaws.iamtoolbox#TestRequestAuthorizationPoliciesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iam_toolbox.types.authorization_id
    import capo_iam_toolbox.types.policy_override_list


class TestRequestAuthorizationPoliciesInput(TypedDict, closed=True):
    authorization_id: "capo_iam_toolbox.types.authorization_id.AuthorizationId"
    """<p>The authorization ID received in the access denied error message. This ID identifies the request to test.</p>"""
    policy_overrides: "capo_iam_toolbox.types.policy_override_list.PolicyOverrideList"
    """<p>One to 10 policy replacements to use for the test. Each policy URI must be unique and must come from <code>GetRequestAuthorizationDetails</code> for the same authorization ID.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: TestRequestAuthorizationPoliciesInput) -> dict:
    out: dict = {}
    import capo_iam_toolbox.types.policy_override_list

    out["policyOverrides"] = capo_iam_toolbox.types.policy_override_list.serialize_json(
        value["policy_overrides"]
    )
    return out


def deserialize_json(data: dict) -> TestRequestAuthorizationPoliciesInput:
    out: TestRequestAuthorizationPoliciesInput = {}  # type: ignore[typeddict-item]
    if data.get("authorizationId") is not None:
        out["authorization_id"] = data["authorizationId"]
    else:
        out["authorization_id"] = ""
    if data.get("policyOverrides") is not None:
        import capo_iam_toolbox.types.policy_override_list

        out["policy_overrides"] = (
            capo_iam_toolbox.types.policy_override_list.deserialize_json(
                data["policyOverrides"]
            )
        )
    else:
        out["policy_overrides"] = []
    return out
