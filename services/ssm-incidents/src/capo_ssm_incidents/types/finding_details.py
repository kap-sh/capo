"""Generated from Smithy shape ``com.amazonaws.ssmincidents#FindingDetails``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_ssm_incidents.errors import DeserializationError
from capo_ssm_incidents.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_ssm_incidents.types.cloud_formation_stack_update
    import capo_ssm_incidents.types.code_deploy_deployment


class FindingDetailsCodeDeployDeploymentMember(TypedDict, closed=True):
    codeDeployDeployment: (
        "capo_ssm_incidents.types.code_deploy_deployment.CodeDeployDeployment"
    )


class FindingDetailsCloudFormationStackUpdateMember(TypedDict, closed=True):
    cloudFormationStackUpdate: "capo_ssm_incidents.types.cloud_formation_stack_update.CloudFormationStackUpdate"


FindingDetails: TypeAlias = (
    FindingDetailsCodeDeployDeploymentMember
    | FindingDetailsCloudFormationStackUpdateMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FindingDetails:
    if data.get("codeDeployDeployment") is not None:
        import capo_ssm_incidents.types.code_deploy_deployment

        return {
            "codeDeployDeployment": capo_ssm_incidents.types.code_deploy_deployment._deserialize_json(
                data["codeDeployDeployment"]
            )
        }
    elif data.get("cloudFormationStackUpdate") is not None:
        import capo_ssm_incidents.types.cloud_formation_stack_update

        return {
            "cloudFormationStackUpdate": capo_ssm_incidents.types.cloud_formation_stack_update._deserialize_json(
                data["cloudFormationStackUpdate"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("FindingDetails: no recognized variant key")
