"""Generated from Smithy shape ``com.amazonaws.codedeploy#ListOnPremisesInstancesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codedeploy.types.instance_name_list
    import capo_codedeploy.types.next_token


class ListOnPremisesInstancesOutput(TypedDict, closed=True):
    instance_names: NotRequired[
        "capo_codedeploy.types.instance_name_list.InstanceNameList"
    ]
    """<p>The list of matching on-premises instance names.</p>"""
    next_token: NotRequired["capo_codedeploy.types.next_token.NextToken"]
    """<p>If a large amount of information is returned, an identifier is also returned. It can be used in a subsequent list on-premises instances call to return the next set of on-premises instances in the list.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListOnPremisesInstancesOutput:
    out: ListOnPremisesInstancesOutput = {}  # type: ignore[typeddict-item]
    if data.get("instanceNames") is not None:
        import capo_codedeploy.types.instance_name_list

        out["instance_names"] = (
            capo_codedeploy.types.instance_name_list._deserialize_aws_json_1_1(
                data["instanceNames"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListOnPremisesInstancesOutput:
    out: ListOnPremisesInstancesOutput = {}  # type: ignore[typeddict-item]
    if data.get("instanceNames") is not None:
        import capo_codedeploy.types.instance_name_list

        out["instance_names"] = (
            capo_codedeploy.types.instance_name_list._deserialize_cbor(
                data["instanceNames"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
