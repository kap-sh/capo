"""Generated from Smithy shape ``com.amazonaws.cognitosync#Dataset``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_sync.types.dataset_name
    import capo_cognito_sync.types.date
    import capo_cognito_sync.types.identity_id
    import capo_cognito_sync.types.long
    import capo_cognito_sync.types.string


class Dataset(TypedDict, closed=True):
    identity_id: NotRequired["capo_cognito_sync.types.identity_id.IdentityId"]
    """A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region."""
    dataset_name: NotRequired["capo_cognito_sync.types.dataset_name.DatasetName"]
    """A string of up to 128 characters. Allowed characters are a-z, A-Z, 0-9, '_' (underscore), '-' (dash), and '.' (dot)."""
    creation_date: NotRequired["capo_cognito_sync.types.date.Date"]
    """Date on which the dataset was created."""
    last_modified_date: NotRequired["capo_cognito_sync.types.date.Date"]
    """Date when the dataset was last modified."""
    last_modified_by: NotRequired["capo_cognito_sync.types.string.String"]
    """The device that made the last change to this dataset."""
    data_storage: NotRequired["capo_cognito_sync.types.long.Long"]
    """Total size in bytes of the records in this dataset."""
    num_records: NotRequired["capo_cognito_sync.types.long.Long"]
    """Number of records in this dataset."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Dataset:
    out: Dataset = {}  # type: ignore[typeddict-item]
    if data.get("IdentityId") is not None:
        out["identity_id"] = data["IdentityId"]
    if data.get("DatasetName") is not None:
        out["dataset_name"] = data["DatasetName"]
    if data.get("CreationDate") is not None:
        import capo_cognito_sync.types.date

        out["creation_date"] = capo_cognito_sync.types.date._deserialize_json(
            data["CreationDate"]
        )
    if data.get("LastModifiedDate") is not None:
        import capo_cognito_sync.types.date

        out["last_modified_date"] = capo_cognito_sync.types.date._deserialize_json(
            data["LastModifiedDate"]
        )
    if data.get("LastModifiedBy") is not None:
        out["last_modified_by"] = data["LastModifiedBy"]
    if data.get("DataStorage") is not None:
        out["data_storage"] = data["DataStorage"]
    if data.get("NumRecords") is not None:
        out["num_records"] = data["NumRecords"]
    return out
