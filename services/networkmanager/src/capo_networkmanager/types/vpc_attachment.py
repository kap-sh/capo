"""Generated from Smithy shape ``com.amazonaws.networkmanager#VpcAttachment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.attachment
    import capo_networkmanager.types.subnet_arn_list
    import capo_networkmanager.types.vpc_options


class VpcAttachment(TypedDict, closed=True):
    attachment: NotRequired["capo_networkmanager.types.attachment.Attachment"]
    """<p>Provides details about the VPC attachment.</p>"""
    subnet_arns: NotRequired["capo_networkmanager.types.subnet_arn_list.SubnetArnList"]
    """<p>The subnet ARNs.</p>"""
    options: NotRequired["capo_networkmanager.types.vpc_options.VpcOptions"]
    """<p>Provides details about the VPC attachment.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VpcAttachment:
    out: VpcAttachment = {}  # type: ignore[typeddict-item]
    if data.get("Attachment") is not None:
        import capo_networkmanager.types.attachment

        out["attachment"] = capo_networkmanager.types.attachment._deserialize_json(
            data["Attachment"]
        )
    if data.get("SubnetArns") is not None:
        import capo_networkmanager.types.subnet_arn_list

        out["subnet_arns"] = (
            capo_networkmanager.types.subnet_arn_list._deserialize_json(
                data["SubnetArns"]
            )
        )
    if data.get("Options") is not None:
        import capo_networkmanager.types.vpc_options

        out["options"] = capo_networkmanager.types.vpc_options._deserialize_json(
            data["Options"]
        )
    return out
