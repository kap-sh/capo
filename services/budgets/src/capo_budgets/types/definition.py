"""Generated from Smithy shape ``com.amazonaws.budgets#Definition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_budgets.types.block_service_action_definition
    import capo_budgets.types.iam_action_definition
    import capo_budgets.types.scp_action_definition
    import capo_budgets.types.ssm_action_definition


class Definition(TypedDict, closed=True):
    iam_action_definition: NotRequired[
        "capo_budgets.types.iam_action_definition.IamActionDefinition"
    ]
    """<p>The Identity and Access Management (IAM) action definition details. </p>"""
    scp_action_definition: NotRequired[
        "capo_budgets.types.scp_action_definition.ScpActionDefinition"
    ]
    """<p>The service control policies (SCPs) action definition details. </p>"""
    ssm_action_definition: NotRequired[
        "capo_budgets.types.ssm_action_definition.SsmActionDefinition"
    ]
    """<p>The Amazon Web Services Systems Manager (SSM) action definition details. </p>"""
    block_service_action_definition: NotRequired[
        "capo_budgets.types.block_service_action_definition.BlockServiceActionDefinition"
    ]
    """<p>The block service action definition details. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Definition) -> dict:
    out: dict = {}
    if "iam_action_definition" in value:
        import capo_budgets.types.iam_action_definition

        out["IamActionDefinition"] = (
            capo_budgets.types.iam_action_definition._serialize_aws_json_1_1(
                value["iam_action_definition"]
            )
        )
    if "scp_action_definition" in value:
        import capo_budgets.types.scp_action_definition

        out["ScpActionDefinition"] = (
            capo_budgets.types.scp_action_definition._serialize_aws_json_1_1(
                value["scp_action_definition"]
            )
        )
    if "ssm_action_definition" in value:
        import capo_budgets.types.ssm_action_definition

        out["SsmActionDefinition"] = (
            capo_budgets.types.ssm_action_definition._serialize_aws_json_1_1(
                value["ssm_action_definition"]
            )
        )
    if "block_service_action_definition" in value:
        import capo_budgets.types.block_service_action_definition

        out["BlockServiceActionDefinition"] = (
            capo_budgets.types.block_service_action_definition._serialize_aws_json_1_1(
                value["block_service_action_definition"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> Definition:
    out: Definition = {}  # type: ignore[typeddict-item]
    if data.get("IamActionDefinition") is not None:
        import capo_budgets.types.iam_action_definition

        out["iam_action_definition"] = (
            capo_budgets.types.iam_action_definition._deserialize_aws_json_1_1(
                data["IamActionDefinition"]
            )
        )
    if data.get("ScpActionDefinition") is not None:
        import capo_budgets.types.scp_action_definition

        out["scp_action_definition"] = (
            capo_budgets.types.scp_action_definition._deserialize_aws_json_1_1(
                data["ScpActionDefinition"]
            )
        )
    if data.get("SsmActionDefinition") is not None:
        import capo_budgets.types.ssm_action_definition

        out["ssm_action_definition"] = (
            capo_budgets.types.ssm_action_definition._deserialize_aws_json_1_1(
                data["SsmActionDefinition"]
            )
        )
    if data.get("BlockServiceActionDefinition") is not None:
        import capo_budgets.types.block_service_action_definition

        out["block_service_action_definition"] = (
            capo_budgets.types.block_service_action_definition._deserialize_aws_json_1_1(
                data["BlockServiceActionDefinition"]
            )
        )
    return out
