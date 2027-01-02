"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#AwsBillingConnectorConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.role_arn


class AwsBillingConnectorConfiguration(TypedDict, closed=True):
    iam_role_arn: "capo_bedrock_agentcore_control.types.role_arn.RoleArn"
    """<p>The Amazon Resource Name (ARN) of the Amazon Web Services Marketplace service-linked role in the account that owns the payment manager. The service sets this value when it creates the connector.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsBillingConnectorConfiguration) -> dict:
    out: dict = {}
    out["iamRoleArn"] = value["iam_role_arn"]
    return out


def _deserialize_json(data: dict) -> AwsBillingConnectorConfiguration:
    out: AwsBillingConnectorConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("iamRoleArn") is not None:
        out["iam_role_arn"] = data["iamRoleArn"]
    else:
        out["iam_role_arn"] = ""
    return out
