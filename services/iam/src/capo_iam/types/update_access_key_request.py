"""Generated from Smithy shape ``com.amazonaws.iam#UpdateAccessKeyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iam.types.access_key_id_type
    import capo_iam.types.existing_user_name_type
    import capo_iam.types.status_type


class UpdateAccessKeyRequest(TypedDict, closed=True):
    user_name: NotRequired[
        "capo_iam.types.existing_user_name_type.existingUserNameType"
    ]
    """<p>The name of the user whose key you want to update.</p> <p>This parameter allows (through its <a href="http://wikipedia.org/wiki/regex">regex pattern</a>) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: _+=,.@-</p>"""
    access_key_id: "capo_iam.types.access_key_id_type.accessKeyIdType"
    """<p>The access key ID of the secret access key you want to update.</p> <p>This parameter allows (through its <a href="http://wikipedia.org/wiki/regex">regex pattern</a>) a string of characters that can consist of any upper or lowercased letter or digit.</p>"""
    status: "capo_iam.types.status_type.statusType"
    """<p> The status you want to assign to the secret access key. <code>Active</code> means that the key can be used for programmatic calls to Amazon Web Services, while <code>Inactive</code> means that the key cannot be used.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: UpdateAccessKeyRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "user_name" in value:
        pairs.append((f"{key_prefix}UserName", str(value["user_name"])))
    pairs.append((f"{key_prefix}AccessKeyId", str(value["access_key_id"])))
    import capo_iam.types.status_type

    capo_iam.types.status_type._serialize_query(
        value["status"], pairs, f"{key_prefix}Status"
    )
