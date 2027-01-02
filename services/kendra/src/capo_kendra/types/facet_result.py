"""Generated from Smithy shape ``com.amazonaws.kendra#FacetResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.document_attribute_key
    import capo_kendra.types.document_attribute_value_count_pair_list
    import capo_kendra.types.document_attribute_value_type


class FacetResult(TypedDict, closed=True):
    document_attribute_key: NotRequired[
        "capo_kendra.types.document_attribute_key.DocumentAttributeKey"
    ]
    """<p>The key for the facet values. This is the same as the <code>DocumentAttributeKey</code> provided in the query.</p>"""
    document_attribute_value_type: NotRequired[
        "capo_kendra.types.document_attribute_value_type.DocumentAttributeValueType"
    ]
    """<p>The data type of the facet value. This is the same as the type defined for the index field when it was created.</p>"""
    document_attribute_value_count_pairs: NotRequired[
        "capo_kendra.types.document_attribute_value_count_pair_list.DocumentAttributeValueCountPairList"
    ]
    """<p>An array of key/value pairs, where the key is the value of the attribute and the count is the number of documents that share the key value.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> FacetResult:
    out: FacetResult = {}  # type: ignore[typeddict-item]
    if data.get("DocumentAttributeKey") is not None:
        out["document_attribute_key"] = data["DocumentAttributeKey"]
    if data.get("DocumentAttributeValueType") is not None:
        import capo_kendra.types.document_attribute_value_type

        out["document_attribute_value_type"] = (
            capo_kendra.types.document_attribute_value_type._deserialize_aws_json_1_1(
                data["DocumentAttributeValueType"]
            )
        )
    if data.get("DocumentAttributeValueCountPairs") is not None:
        import capo_kendra.types.document_attribute_value_count_pair_list

        out["document_attribute_value_count_pairs"] = (
            capo_kendra.types.document_attribute_value_count_pair_list._deserialize_aws_json_1_1(
                data["DocumentAttributeValueCountPairs"]
            )
        )
    return out
