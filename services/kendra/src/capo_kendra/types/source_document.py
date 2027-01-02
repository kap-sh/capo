"""Generated from Smithy shape ``com.amazonaws.kendra#SourceDocument``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.document_attribute_key_list
    import capo_kendra.types.document_attribute_list
    import capo_kendra.types.string


class SourceDocument(TypedDict, closed=True):
    document_id: NotRequired["capo_kendra.types.string.String"]
    """<p>The identifier of the document used for a query suggestion.</p>"""
    suggestion_attributes: NotRequired[
        "capo_kendra.types.document_attribute_key_list.DocumentAttributeKeyList"
    ]
    """<p>The document fields/attributes used for a query suggestion.</p>"""
    additional_attributes: NotRequired[
        "capo_kendra.types.document_attribute_list.DocumentAttributeList"
    ]
    """<p>The additional fields/attributes to include in the response. You can use additional fields to provide extra information in the response. Additional fields are not used to based suggestions on.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SourceDocument:
    out: SourceDocument = {}  # type: ignore[typeddict-item]
    if data.get("DocumentId") is not None:
        out["document_id"] = data["DocumentId"]
    if data.get("SuggestionAttributes") is not None:
        import capo_kendra.types.document_attribute_key_list

        out["suggestion_attributes"] = (
            capo_kendra.types.document_attribute_key_list._deserialize_aws_json_1_1(
                data["SuggestionAttributes"]
            )
        )
    if data.get("AdditionalAttributes") is not None:
        import capo_kendra.types.document_attribute_list

        out["additional_attributes"] = (
            capo_kendra.types.document_attribute_list._deserialize_aws_json_1_1(
                data["AdditionalAttributes"]
            )
        )
    return out
