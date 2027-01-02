"""Generated from Smithy shape ``com.amazonaws.backupgateway#GetHypervisorOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup_gateway.types.hypervisor_details


class GetHypervisorOutput(TypedDict, closed=True):
    hypervisor: NotRequired[
        "capo_backup_gateway.types.hypervisor_details.HypervisorDetails"
    ]
    """<p>Details about the requested hypervisor.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetHypervisorOutput:
    out: GetHypervisorOutput = {}  # type: ignore[typeddict-item]
    if data.get("Hypervisor") is not None:
        import capo_backup_gateway.types.hypervisor_details

        out["hypervisor"] = (
            capo_backup_gateway.types.hypervisor_details._deserialize_aws_json_1_0(
                data["Hypervisor"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> GetHypervisorOutput:
    out: GetHypervisorOutput = {}  # type: ignore[typeddict-item]
    if data.get("Hypervisor") is not None:
        import capo_backup_gateway.types.hypervisor_details

        out["hypervisor"] = (
            capo_backup_gateway.types.hypervisor_details._deserialize_cbor(
                data["Hypervisor"]
            )
        )
    return out
