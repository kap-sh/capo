"""Generated from Smithy shape ``com.amazonaws.codedeploy#ListDeploymentGroupsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codedeploy.types.application_name
    import capo_codedeploy.types.next_token


class ListDeploymentGroupsInput(TypedDict, closed=True):
    application_name: "capo_codedeploy.types.application_name.ApplicationName"
    """<p>The name of an CodeDeploy application associated with the user or Amazon Web Services account.</p>"""
    next_token: NotRequired["capo_codedeploy.types.next_token.NextToken"]
    """<p>An identifier returned from the previous list deployment groups call. It can be used to return the next set of deployment groups in the list.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListDeploymentGroupsInput) -> dict:
    out: dict = {}
    out["applicationName"] = value["application_name"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListDeploymentGroupsInput) -> dict:
    out: dict = {}
    out["applicationName"] = value["application_name"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
