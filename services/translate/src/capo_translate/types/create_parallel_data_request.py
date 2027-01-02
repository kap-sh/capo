"""Generated from Smithy shape ``com.amazonaws.translate#CreateParallelDataRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_translate.types.client_token_string
    import capo_translate.types.description
    import capo_translate.types.encryption_key
    import capo_translate.types.parallel_data_config
    import capo_translate.types.resource_name
    import capo_translate.types.tag_list


class CreateParallelDataRequest(TypedDict, closed=True):
    name: "capo_translate.types.resource_name.ResourceName"
    """<p>A custom name for the parallel data resource in Amazon Translate. You must assign a name that is unique in the account and region.</p>"""
    description: NotRequired["capo_translate.types.description.Description"]
    """<p>A custom description for the parallel data resource in Amazon Translate.</p>"""
    parallel_data_config: "capo_translate.types.parallel_data_config.ParallelDataConfig"
    """<p>Specifies the format and S3 location of the parallel data input file.</p>"""
    encryption_key: NotRequired["capo_translate.types.encryption_key.EncryptionKey"]
    client_token: "capo_translate.types.client_token_string.ClientTokenString"
    """<p>A unique identifier for the request. This token is automatically generated when you use Amazon Translate through an AWS SDK.</p>"""
    tags: NotRequired["capo_translate.types.tag_list.TagList"]
    """<p>Tags to be associated with this resource. A tag is a key-value pair that adds metadata to a resource. Each tag key for the resource must be unique. For more information, see <a href="https://docs.aws.amazon.com/translate/latest/dg/tagging.html"> Tagging your resources</a>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateParallelDataRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    import capo_translate.types.parallel_data_config

    out["ParallelDataConfig"] = (
        capo_translate.types.parallel_data_config._serialize_aws_json_1_1(
            value["parallel_data_config"]
        )
    )
    if "encryption_key" in value:
        import capo_translate.types.encryption_key

        out["EncryptionKey"] = (
            capo_translate.types.encryption_key._serialize_aws_json_1_1(
                value["encryption_key"]
            )
        )
    out["ClientToken"] = value["client_token"]
    if "tags" in value:
        import capo_translate.types.tag_list

        out["Tags"] = capo_translate.types.tag_list._serialize_aws_json_1_1(
            value["tags"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateParallelDataRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    import capo_translate.types.parallel_data_config

    out["ParallelDataConfig"] = (
        capo_translate.types.parallel_data_config._serialize_cbor(
            value["parallel_data_config"]
        )
    )
    if "encryption_key" in value:
        import capo_translate.types.encryption_key

        out["EncryptionKey"] = capo_translate.types.encryption_key._serialize_cbor(
            value["encryption_key"]
        )
    out["ClientToken"] = value["client_token"]
    if "tags" in value:
        import capo_translate.types.tag_list

        out["Tags"] = capo_translate.types.tag_list._serialize_cbor(value["tags"])
    return out
