"""Generated from Smithy shape ``com.amazonaws.kendra#AttributeSuggestionsDescribeConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.attribute_suggestions_mode
    import capo_kendra.types.suggestable_config_list


class AttributeSuggestionsDescribeConfig(TypedDict, closed=True):
    suggestable_config_list: NotRequired[
        "capo_kendra.types.suggestable_config_list.SuggestableConfigList"
    ]
    """<p>The list of fields/attributes that you want to set as suggestible for query suggestions.</p>"""
    attribute_suggestions_mode: NotRequired[
        "capo_kendra.types.attribute_suggestions_mode.AttributeSuggestionsMode"
    ]
    """<p>The mode is set to either <code>ACTIVE</code> or <code>INACTIVE</code>. If the <code>Mode</code> for query history is set to <code>ENABLED</code> when calling <a href="https://docs.aws.amazon.com/kendra/latest/dg/API_UpdateQuerySuggestionsConfig.html">UpdateQuerySuggestionsConfig</a> and <code>AttributeSuggestionsMode</code> to use fields/attributes is set to <code>ACTIVE</code>, and you haven't set your <code>SuggestionTypes</code> preference to <code>DOCUMENT_ATTRIBUTES</code>, then Amazon Kendra uses the query history.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AttributeSuggestionsDescribeConfig:
    out: AttributeSuggestionsDescribeConfig = {}  # type: ignore[typeddict-item]
    if data.get("SuggestableConfigList") is not None:
        import capo_kendra.types.suggestable_config_list

        out["suggestable_config_list"] = (
            capo_kendra.types.suggestable_config_list._deserialize_aws_json_1_1(
                data["SuggestableConfigList"]
            )
        )
    if data.get("AttributeSuggestionsMode") is not None:
        import capo_kendra.types.attribute_suggestions_mode

        out["attribute_suggestions_mode"] = (
            capo_kendra.types.attribute_suggestions_mode._deserialize_aws_json_1_1(
                data["AttributeSuggestionsMode"]
            )
        )
    return out
