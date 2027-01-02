"""Generated from Smithy shape ``com.amazonaws.licensemanagerusersubscriptions#DisassociateUserResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_license_manager_user_subscriptions.errors import DeserializationError

if TYPE_CHECKING:
    import capo_license_manager_user_subscriptions.types.instance_user_summary


class DisassociateUserResponse(TypedDict, closed=True):
    instance_user_summary: "capo_license_manager_user_subscriptions.types.instance_user_summary.InstanceUserSummary"
    """<p>Metadata that describes the associate user operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DisassociateUserResponse:
    out: DisassociateUserResponse = {}  # type: ignore[typeddict-item]
    if data.get("InstanceUserSummary") is not None:
        import capo_license_manager_user_subscriptions.types.instance_user_summary

        out["instance_user_summary"] = (
            capo_license_manager_user_subscriptions.types.instance_user_summary._deserialize_json(
                data["InstanceUserSummary"]
            )
        )
    else:
        raise DeserializationError(
            "DisassociateUserResponse.instance_user_summary required"
        )
    return out
