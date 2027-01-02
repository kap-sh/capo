"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#PutResourcePolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.resource_policy


class PutResourcePolicyResponse(TypedDict, closed=True):
    resource_policy: NotRequired[
        "capo_redshift_serverless.types.resource_policy.ResourcePolicy"
    ]
    """<p>The policy that was created or updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutResourcePolicyResponse:
    out: PutResourcePolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("resourcePolicy") is not None:
        import capo_redshift_serverless.types.resource_policy

        out["resource_policy"] = (
            capo_redshift_serverless.types.resource_policy._deserialize_aws_json_1_1(
                data["resourcePolicy"]
            )
        )
    return out
