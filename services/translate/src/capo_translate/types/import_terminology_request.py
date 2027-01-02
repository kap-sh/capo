"""Generated from Smithy shape ``com.amazonaws.translate#ImportTerminologyRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_translate.types.description
    import capo_translate.types.encryption_key
    import capo_translate.types.merge_strategy
    import capo_translate.types.resource_name
    import capo_translate.types.tag_list
    import capo_translate.types.terminology_data


class ImportTerminologyRequest(TypedDict, closed=True):
    name: "capo_translate.types.resource_name.ResourceName"
    """<p>The name of the custom terminology being imported.</p>"""
    merge_strategy: "capo_translate.types.merge_strategy.MergeStrategy"
    """<p>The merge strategy of the custom terminology being imported. Currently, only the OVERWRITE merge strategy is supported. In this case, the imported terminology will overwrite an existing terminology of the same name.</p>"""
    description: NotRequired["capo_translate.types.description.Description"]
    """<p>The description of the custom terminology being imported.</p>"""
    terminology_data: "capo_translate.types.terminology_data.TerminologyData"
    """<p>The terminology data for the custom terminology being imported.</p>"""
    encryption_key: NotRequired["capo_translate.types.encryption_key.EncryptionKey"]
    """<p>The encryption key for the custom terminology being imported.</p>"""
    tags: NotRequired["capo_translate.types.tag_list.TagList"]
    """<p>Tags to be associated with this resource. A tag is a key-value pair that adds metadata to a resource. Each tag key for the resource must be unique. For more information, see <a href="https://docs.aws.amazon.com/translate/latest/dg/tagging.html"> Tagging your resources</a>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ImportTerminologyRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    import capo_translate.types.merge_strategy

    out["MergeStrategy"] = capo_translate.types.merge_strategy._serialize_aws_json_1_1(
        value["merge_strategy"]
    )
    if "description" in value:
        out["Description"] = value["description"]
    import capo_translate.types.terminology_data

    out["TerminologyData"] = (
        capo_translate.types.terminology_data._serialize_aws_json_1_1(
            value["terminology_data"]
        )
    )
    if "encryption_key" in value:
        import capo_translate.types.encryption_key

        out["EncryptionKey"] = (
            capo_translate.types.encryption_key._serialize_aws_json_1_1(
                value["encryption_key"]
            )
        )
    if "tags" in value:
        import capo_translate.types.tag_list

        out["Tags"] = capo_translate.types.tag_list._serialize_aws_json_1_1(
            value["tags"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ImportTerminologyRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    import capo_translate.types.merge_strategy

    out["MergeStrategy"] = capo_translate.types.merge_strategy._serialize_cbor(
        value["merge_strategy"]
    )
    if "description" in value:
        out["Description"] = value["description"]
    import capo_translate.types.terminology_data

    out["TerminologyData"] = capo_translate.types.terminology_data._serialize_cbor(
        value["terminology_data"]
    )
    if "encryption_key" in value:
        import capo_translate.types.encryption_key

        out["EncryptionKey"] = capo_translate.types.encryption_key._serialize_cbor(
            value["encryption_key"]
        )
    if "tags" in value:
        import capo_translate.types.tag_list

        out["Tags"] = capo_translate.types.tag_list._serialize_cbor(value["tags"])
    return out


def _redact_sensitive(value: ImportTerminologyRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "terminology_data" in value:
        import capo_translate.types.terminology_data

        out["terminology_data"] = (
            capo_translate.types.terminology_data._redact_sensitive(
                value["terminology_data"]
            )
        )
    return out
