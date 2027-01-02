"""Generated from Smithy shape ``com.amazonaws.backupgateway#PutHypervisorPropertyMappingsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup_gateway.types.server_arn


class PutHypervisorPropertyMappingsOutput(TypedDict, closed=True):
    hypervisor_arn: NotRequired["capo_backup_gateway.types.server_arn.ServerArn"]
    """<p>The Amazon Resource Name (ARN) of the hypervisor.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> PutHypervisorPropertyMappingsOutput:
    out: PutHypervisorPropertyMappingsOutput = {}  # type: ignore[typeddict-item]
    if data.get("HypervisorArn") is not None:
        out["hypervisor_arn"] = data["HypervisorArn"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> PutHypervisorPropertyMappingsOutput:
    out: PutHypervisorPropertyMappingsOutput = {}  # type: ignore[typeddict-item]
    if data.get("HypervisorArn") is not None:
        out["hypervisor_arn"] = data["HypervisorArn"]
    return out
