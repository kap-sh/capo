"""Generated from Smithy shape ``com.amazonaws.codedeploy#BatchGetDeploymentGroupsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codedeploy.types.application_name
    import capo_codedeploy.types.deployment_groups_list


class BatchGetDeploymentGroupsInput(TypedDict, closed=True):
    application_name: "capo_codedeploy.types.application_name.ApplicationName"
    """<p>The name of an CodeDeploy application associated with the applicable user or Amazon Web Services account.</p>"""
    deployment_group_names: (
        "capo_codedeploy.types.deployment_groups_list.DeploymentGroupsList"
    )
    """<p>The names of the deployment groups.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchGetDeploymentGroupsInput) -> dict:
    out: dict = {}
    out["applicationName"] = value["application_name"]
    import capo_codedeploy.types.deployment_groups_list

    out["deploymentGroupNames"] = (
        capo_codedeploy.types.deployment_groups_list._serialize_aws_json_1_1(
            value["deployment_group_names"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: BatchGetDeploymentGroupsInput) -> dict:
    out: dict = {}
    out["applicationName"] = value["application_name"]
    import capo_codedeploy.types.deployment_groups_list

    out["deploymentGroupNames"] = (
        capo_codedeploy.types.deployment_groups_list._serialize_cbor(
            value["deployment_group_names"]
        )
    )
    return out
