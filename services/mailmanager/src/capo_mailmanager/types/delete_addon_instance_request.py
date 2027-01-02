"""Generated from Smithy shape ``com.amazonaws.mailmanager#DeleteAddonInstanceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mailmanager.types.addon_instance_id


class DeleteAddonInstanceRequest(TypedDict, closed=True):
    addon_instance_id: "capo_mailmanager.types.addon_instance_id.AddonInstanceId"
    """<p>The Add On instance ID to delete.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DeleteAddonInstanceRequest) -> dict:
    out: dict = {}
    out["AddonInstanceId"] = value["addon_instance_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteAddonInstanceRequest) -> dict:
    out: dict = {}
    out["AddonInstanceId"] = value["addon_instance_id"]
    return out
