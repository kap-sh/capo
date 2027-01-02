"""Generated from Smithy shape ``com.amazonaws.transfer#DescribeSecurityPolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_transfer.errors import DeserializationError

if TYPE_CHECKING:
    import capo_transfer.types.described_security_policy


class DescribeSecurityPolicyResponse(TypedDict, closed=True):
    security_policy: (
        "capo_transfer.types.described_security_policy.DescribedSecurityPolicy"
    )
    """<p>An array containing the properties of the security policy.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeSecurityPolicyResponse:
    out: DescribeSecurityPolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("SecurityPolicy") is not None:
        import capo_transfer.types.described_security_policy

        out["security_policy"] = (
            capo_transfer.types.described_security_policy._deserialize_aws_json_1_1(
                data["SecurityPolicy"]
            )
        )
    else:
        raise DeserializationError(
            "DescribeSecurityPolicyResponse.security_policy required"
        )
    return out
