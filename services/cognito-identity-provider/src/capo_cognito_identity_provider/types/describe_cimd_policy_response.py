"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#DescribeCIMDPolicyResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_cognito_identity_provider.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.cimd_policy_type


class DescribeCIMDPolicyResponse(TypedDict, closed=True):
    cimd_policy: "capo_cognito_identity_provider.types.cimd_policy_type.CIMDPolicyType"
    """<p>The configuration of the requested CIMD policy.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DescribeCIMDPolicyResponse) -> dict:
    out: dict = {}
    import capo_cognito_identity_provider.types.cimd_policy_type

    out["CIMDPolicy"] = (
        capo_cognito_identity_provider.types.cimd_policy_type.serialize_aws_json_1_1(
            value["cimd_policy"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> DescribeCIMDPolicyResponse:
    out: DescribeCIMDPolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("CIMDPolicy") is not None:
        import capo_cognito_identity_provider.types.cimd_policy_type

        out["cimd_policy"] = (
            capo_cognito_identity_provider.types.cimd_policy_type.deserialize_aws_json_1_1(
                data["CIMDPolicy"]
            )
        )
    else:
        raise DeserializationError("DescribeCIMDPolicyResponse.cimd_policy required")
    return out


def redact_sensitive(value: DescribeCIMDPolicyResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "cimd_policy" in value:
        import capo_cognito_identity_provider.types.cimd_policy_type

        out["cimd_policy"] = (
            capo_cognito_identity_provider.types.cimd_policy_type.redact_sensitive(
                value["cimd_policy"]
            )
        )
    return out
