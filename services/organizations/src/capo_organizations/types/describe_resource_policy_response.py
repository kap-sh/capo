"""Generated from Smithy shape ``com.amazonaws.organizations#DescribeResourcePolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_organizations.types.resource_policy


class DescribeResourcePolicyResponse(TypedDict, closed=True):
    resource_policy: NotRequired[
        "capo_organizations.types.resource_policy.ResourcePolicy"
    ]
    """<p>A structure that contains details about the resource policy.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeResourcePolicyResponse:
    out: DescribeResourcePolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResourcePolicy") is not None:
        import capo_organizations.types.resource_policy

        out["resource_policy"] = (
            capo_organizations.types.resource_policy._deserialize_aws_json_1_1(
                data["ResourcePolicy"]
            )
        )
    return out
