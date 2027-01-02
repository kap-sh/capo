"""Generated from Smithy shape ``com.amazonaws.kendra#AccessControlListConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.s3_object_key


class AccessControlListConfiguration(TypedDict, closed=True):
    key_path: NotRequired["capo_kendra.types.s3_object_key.S3ObjectKey"]
    """<p>Path to the Amazon S3 bucket that contains the ACL files.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AccessControlListConfiguration) -> dict:
    out: dict = {}
    if "key_path" in value:
        out["KeyPath"] = value["key_path"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> AccessControlListConfiguration:
    out: AccessControlListConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("KeyPath") is not None:
        out["key_path"] = data["KeyPath"]
    return out
