"""Generated from Smithy shape ``com.amazonaws.directoryservice#DisableCAEnrollmentPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.directory_id


class DisableCAEnrollmentPolicyRequest(TypedDict, closed=True):
    directory_id: "capo_directory_service.types.directory_id.DirectoryId"
    """<p>The identifier of the directory for which to disable the CA enrollment policy.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DisableCAEnrollmentPolicyRequest) -> dict:
    out: dict = {}
    out["DirectoryId"] = value["directory_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DisableCAEnrollmentPolicyRequest) -> dict:
    out: dict = {}
    out["DirectoryId"] = value["directory_id"]
    return out
