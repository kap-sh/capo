"""Generated from Smithy shape ``com.amazonaws.storagegateway#ListAutomaticTapeCreationPoliciesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.automatic_tape_creation_policy_infos


class ListAutomaticTapeCreationPoliciesOutput(TypedDict, closed=True):
    automatic_tape_creation_policy_infos: NotRequired[
        "capo_storage_gateway.types.automatic_tape_creation_policy_infos.AutomaticTapeCreationPolicyInfos"
    ]
    """<p>Gets a listing of information about the gateway's automatic tape creation policies, including the automatic tape creation rules and the gateway that is using the policies.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListAutomaticTapeCreationPoliciesOutput:
    out: ListAutomaticTapeCreationPoliciesOutput = {}  # type: ignore[typeddict-item]
    if data.get("AutomaticTapeCreationPolicyInfos") is not None:
        import capo_storage_gateway.types.automatic_tape_creation_policy_infos

        out["automatic_tape_creation_policy_infos"] = (
            capo_storage_gateway.types.automatic_tape_creation_policy_infos._deserialize_aws_json_1_1(
                data["AutomaticTapeCreationPolicyInfos"]
            )
        )
    return out
