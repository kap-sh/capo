"""Generated from Smithy shape ``com.amazonaws.kendra#AttributeSuggestionsGetConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.attribute_filter
    import capo_kendra.types.document_attribute_key_list
    import capo_kendra.types.user_context


class AttributeSuggestionsGetConfig(TypedDict, closed=True):
    suggestion_attributes: NotRequired[
        "capo_kendra.types.document_attribute_key_list.DocumentAttributeKeyList"
    ]
    """<p>The list of document field/attribute keys or field names to use for query suggestions. If the content within any of the fields match what your user starts typing as their query, then the field content is returned as a query suggestion.</p>"""
    additional_response_attributes: NotRequired[
        "capo_kendra.types.document_attribute_key_list.DocumentAttributeKeyList"
    ]
    """<p>The list of additional document field/attribute keys or field names to include in the response. You can use additional fields to provide extra information in the response. Additional fields are not used to based suggestions on.</p>"""
    attribute_filter: NotRequired["capo_kendra.types.attribute_filter.AttributeFilter"]
    """<p>Filters the search results based on document fields/attributes.</p>"""
    user_context: NotRequired["capo_kendra.types.user_context.UserContext"]
    """<p>Applies user context filtering so that only users who are given access to certain documents see these document in their search results.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AttributeSuggestionsGetConfig) -> dict:
    out: dict = {}
    if "suggestion_attributes" in value:
        import capo_kendra.types.document_attribute_key_list

        out["SuggestionAttributes"] = (
            capo_kendra.types.document_attribute_key_list._serialize_aws_json_1_1(
                value["suggestion_attributes"]
            )
        )
    if "additional_response_attributes" in value:
        import capo_kendra.types.document_attribute_key_list

        out["AdditionalResponseAttributes"] = (
            capo_kendra.types.document_attribute_key_list._serialize_aws_json_1_1(
                value["additional_response_attributes"]
            )
        )
    if "attribute_filter" in value:
        import capo_kendra.types.attribute_filter

        out["AttributeFilter"] = (
            capo_kendra.types.attribute_filter._serialize_aws_json_1_1(
                value["attribute_filter"]
            )
        )
    if "user_context" in value:
        import capo_kendra.types.user_context

        out["UserContext"] = capo_kendra.types.user_context._serialize_aws_json_1_1(
            value["user_context"]
        )
    return out
