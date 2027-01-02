"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#ProvisionByoipCidrResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_global_accelerator.types.byoip_cidr


class ProvisionByoipCidrResponse(TypedDict, closed=True):
    byoip_cidr: NotRequired["capo_global_accelerator.types.byoip_cidr.ByoipCidr"]
    """<p>Information about the address range.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ProvisionByoipCidrResponse:
    out: ProvisionByoipCidrResponse = {}  # type: ignore[typeddict-item]
    if data.get("ByoipCidr") is not None:
        import capo_global_accelerator.types.byoip_cidr

        out["byoip_cidr"] = (
            capo_global_accelerator.types.byoip_cidr._deserialize_aws_json_1_1(
                data["ByoipCidr"]
            )
        )
    return out
