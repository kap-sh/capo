"""Generated from Smithy shape ``com.amazonaws.s3tables#PutStorageLensConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3tables.errors import DeserializationError

if TYPE_CHECKING:
    import capo_s3tables.types.storage_lens_configuration
    import capo_s3tables.types.storage_lens_configuration_id
    import capo_s3tables.types.tags


class PutStorageLensConfigurationRequest(TypedDict, closed=True):
    storage_lens_id: (
        "capo_s3tables.types.storage_lens_configuration_id.StorageLensConfigurationId"
    )
    """<p>The ID of the S3 Storage Lens configuration. It must match the <code>id</code> in <code>storageLensConfiguration</code>.</p>"""
    storage_lens_configuration: (
        "capo_s3tables.types.storage_lens_configuration.StorageLensConfiguration"
    )
    """<p>The S3 Storage Lens configuration.</p>"""
    tags: NotRequired["capo_s3tables.types.tags.Tags"]
    """<p>A map of user-defined tags that you would like to apply to the S3 Storage Lens configuration. A tag is a key-value pair that you apply to your resources. Tags can help you organize, track costs for, and control access to resources. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html">Tagging for cost allocation or attribute-based access control (ABAC)</a>.</p> <p>If you specify <code>tags</code> for an existing configuration, they replace all of its tags. To remove all of its tags, specify an empty map. If you don't specify <code>tags</code>, the existing tags don't change. A configuration can have up to 50 tags.</p> <note> <p>You must have the <code>s3tables:TagResource</code> permission in addition to the <code>s3tables:PutStorageLensConfiguration</code> permission to apply tags. To remove tags from an existing configuration, you must also have the <code>s3tables:UntagResource</code> permission.</p> </note>"""


# --- restJson1 ser/de ---
def serialize_json(value: PutStorageLensConfigurationRequest) -> dict:
    out: dict = {}
    import capo_s3tables.types.storage_lens_configuration

    out["storageLensConfiguration"] = (
        capo_s3tables.types.storage_lens_configuration.serialize_json(
            value["storage_lens_configuration"]
        )
    )
    if "tags" in value:
        import capo_s3tables.types.tags

        out["tags"] = capo_s3tables.types.tags.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> PutStorageLensConfigurationRequest:
    out: PutStorageLensConfigurationRequest = {}  # type: ignore[typeddict-item]
    if data.get("storageLensId") is not None:
        out["storage_lens_id"] = data["storageLensId"]
    else:
        out["storage_lens_id"] = ""
    if data.get("storageLensConfiguration") is not None:
        import capo_s3tables.types.storage_lens_configuration

        out["storage_lens_configuration"] = (
            capo_s3tables.types.storage_lens_configuration.deserialize_json(
                data["storageLensConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "PutStorageLensConfigurationRequest.storage_lens_configuration required"
        )
    if data.get("tags") is not None:
        import capo_s3tables.types.tags

        out["tags"] = capo_s3tables.types.tags.deserialize_json(data["tags"])
    return out
