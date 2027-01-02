"""Generated from Smithy shape ``com.amazonaws.ivsrealtime#CreateStorageConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ivs_realtime.types.s3_storage_configuration
    import capo_ivs_realtime.types.storage_configuration_name
    import capo_ivs_realtime.types.tags


class CreateStorageConfigurationRequest(TypedDict, closed=True):
    name: NotRequired[
        "capo_ivs_realtime.types.storage_configuration_name.StorageConfigurationName"
    ]
    """<p>Storage configuration name. The value does not need to be unique.</p>"""
    s3: "capo_ivs_realtime.types.s3_storage_configuration.S3StorageConfiguration"
    """<p>A complex type that contains a storage configuration for where recorded video will be stored.</p>"""
    tags: NotRequired["capo_ivs_realtime.types.tags.Tags"]
    """<p>Tags attached to the resource. Array of maps, each of the form <code>string:string (key:value)</code>. See <a href="https://docs.aws.amazon.com/tag-editor/latest/userguide/best-practices-and-strats.html">Best practices and strategies</a> in <i>Tagging AWS Resources and Tag Editor</i> for details, including restrictions that apply to tags and "Tag naming limits and requirements"; Amazon IVS has no constraints on tags beyond what is documented there.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateStorageConfigurationRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    import capo_ivs_realtime.types.s3_storage_configuration

    out["s3"] = capo_ivs_realtime.types.s3_storage_configuration._serialize_json(
        value["s3"]
    )
    if "tags" in value:
        import capo_ivs_realtime.types.tags

        out["tags"] = capo_ivs_realtime.types.tags._serialize_json(value["tags"])
    return out
