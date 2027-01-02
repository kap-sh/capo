"""Generated from Smithy shape ``com.amazonaws.codedeploy#ListDeploymentInstancesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codedeploy.types.instances_list
    import capo_codedeploy.types.next_token


class ListDeploymentInstancesOutput(TypedDict, closed=True):
    instances_list: NotRequired["capo_codedeploy.types.instances_list.InstancesList"]
    """<p>A list of instance IDs.</p>"""
    next_token: NotRequired["capo_codedeploy.types.next_token.NextToken"]
    """<p>If a large amount of information is returned, an identifier is also returned. It can be used in a subsequent list deployment instances call to return the next set of deployment instances in the list.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListDeploymentInstancesOutput:
    out: ListDeploymentInstancesOutput = {}  # type: ignore[typeddict-item]
    if data.get("instancesList") is not None:
        import capo_codedeploy.types.instances_list

        out["instances_list"] = (
            capo_codedeploy.types.instances_list._deserialize_aws_json_1_1(
                data["instancesList"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListDeploymentInstancesOutput:
    out: ListDeploymentInstancesOutput = {}  # type: ignore[typeddict-item]
    if data.get("instancesList") is not None:
        import capo_codedeploy.types.instances_list

        out["instances_list"] = capo_codedeploy.types.instances_list._deserialize_cbor(
            data["instancesList"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
