"""Generated from Smithy shape ``com.amazonaws.directoryservice#SharedDirectory``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.created_date_time
    import capo_directory_service.types.customer_id
    import capo_directory_service.types.directory_id
    import capo_directory_service.types.last_updated_date_time
    import capo_directory_service.types.notes
    import capo_directory_service.types.share_method
    import capo_directory_service.types.share_status


class SharedDirectory(TypedDict, closed=True):
    owner_account_id: NotRequired["capo_directory_service.types.customer_id.CustomerId"]
    """<p>Identifier of the directory owner account, which contains the directory that has been shared to the consumer account.</p>"""
    owner_directory_id: NotRequired[
        "capo_directory_service.types.directory_id.DirectoryId"
    ]
    """<p>Identifier of the directory in the directory owner account. </p>"""
    share_method: NotRequired["capo_directory_service.types.share_method.ShareMethod"]
    """<p>The method used when sharing a directory to determine whether the directory should be shared within your Amazon Web Services organization (<code>ORGANIZATIONS</code>) or with any Amazon Web Services account by sending a shared directory request (<code>HANDSHAKE</code>).</p>"""
    shared_account_id: NotRequired[
        "capo_directory_service.types.customer_id.CustomerId"
    ]
    """<p>Identifier of the directory consumer account that has access to the shared directory (<code>OwnerDirectoryId</code>) in the directory owner account.</p>"""
    shared_directory_id: NotRequired[
        "capo_directory_service.types.directory_id.DirectoryId"
    ]
    """<p>Identifier of the shared directory in the directory consumer account. This identifier is different for each directory owner account.</p>"""
    share_status: NotRequired["capo_directory_service.types.share_status.ShareStatus"]
    """<p>Current directory status of the shared Managed Microsoft AD directory.</p>"""
    share_notes: NotRequired["capo_directory_service.types.notes.Notes"]
    """<p>A directory share request that is sent by the directory owner to the directory consumer. The request includes a typed message to help the directory consumer administrator determine whether to approve or reject the share invitation.</p>"""
    created_date_time: NotRequired[
        "capo_directory_service.types.created_date_time.CreatedDateTime"
    ]
    """<p>The date and time that the shared directory was created.</p>"""
    last_updated_date_time: NotRequired[
        "capo_directory_service.types.last_updated_date_time.LastUpdatedDateTime"
    ]
    """<p>The date and time that the shared directory was last updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SharedDirectory:
    out: SharedDirectory = {}  # type: ignore[typeddict-item]
    if data.get("OwnerAccountId") is not None:
        out["owner_account_id"] = data["OwnerAccountId"]
    if data.get("OwnerDirectoryId") is not None:
        out["owner_directory_id"] = data["OwnerDirectoryId"]
    if data.get("ShareMethod") is not None:
        import capo_directory_service.types.share_method

        out["share_method"] = (
            capo_directory_service.types.share_method._deserialize_aws_json_1_1(
                data["ShareMethod"]
            )
        )
    if data.get("SharedAccountId") is not None:
        out["shared_account_id"] = data["SharedAccountId"]
    if data.get("SharedDirectoryId") is not None:
        out["shared_directory_id"] = data["SharedDirectoryId"]
    if data.get("ShareStatus") is not None:
        import capo_directory_service.types.share_status

        out["share_status"] = (
            capo_directory_service.types.share_status._deserialize_aws_json_1_1(
                data["ShareStatus"]
            )
        )
    if data.get("ShareNotes") is not None:
        out["share_notes"] = data["ShareNotes"]
    if data.get("CreatedDateTime") is not None:
        import capo_directory_service.types.created_date_time

        out["created_date_time"] = (
            capo_directory_service.types.created_date_time._deserialize_aws_json_1_1(
                data["CreatedDateTime"]
            )
        )
    if data.get("LastUpdatedDateTime") is not None:
        import capo_directory_service.types.last_updated_date_time

        out["last_updated_date_time"] = (
            capo_directory_service.types.last_updated_date_time._deserialize_aws_json_1_1(
                data["LastUpdatedDateTime"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> SharedDirectory:
    out: SharedDirectory = {}  # type: ignore[typeddict-item]
    if data.get("OwnerAccountId") is not None:
        out["owner_account_id"] = data["OwnerAccountId"]
    if data.get("OwnerDirectoryId") is not None:
        out["owner_directory_id"] = data["OwnerDirectoryId"]
    if data.get("ShareMethod") is not None:
        import capo_directory_service.types.share_method

        out["share_method"] = (
            capo_directory_service.types.share_method._deserialize_cbor(
                data["ShareMethod"]
            )
        )
    if data.get("SharedAccountId") is not None:
        out["shared_account_id"] = data["SharedAccountId"]
    if data.get("SharedDirectoryId") is not None:
        out["shared_directory_id"] = data["SharedDirectoryId"]
    if data.get("ShareStatus") is not None:
        import capo_directory_service.types.share_status

        out["share_status"] = (
            capo_directory_service.types.share_status._deserialize_cbor(
                data["ShareStatus"]
            )
        )
    if data.get("ShareNotes") is not None:
        out["share_notes"] = data["ShareNotes"]
    if data.get("CreatedDateTime") is not None:
        import capo_directory_service.types.created_date_time

        out["created_date_time"] = (
            capo_directory_service.types.created_date_time._deserialize_cbor(
                data["CreatedDateTime"]
            )
        )
    if data.get("LastUpdatedDateTime") is not None:
        import capo_directory_service.types.last_updated_date_time

        out["last_updated_date_time"] = (
            capo_directory_service.types.last_updated_date_time._deserialize_cbor(
                data["LastUpdatedDateTime"]
            )
        )
    return out


def _redact_sensitive(value: SharedDirectory) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "share_notes" in value:
        out["share_notes"] = "*** Sensitive Data Redacted ***"
    return out
