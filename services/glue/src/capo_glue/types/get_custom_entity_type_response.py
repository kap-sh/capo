"""Generated from Smithy shape ``com.amazonaws.glue#GetCustomEntityTypeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.context_words
    import capo_glue.types.name_string


class GetCustomEntityTypeResponse(TypedDict, closed=True):
    name: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>The name of the custom pattern that you retrieved.</p>"""
    regex_string: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>A regular expression string that is used for detecting sensitive data in a custom pattern.</p>"""
    context_words: NotRequired["capo_glue.types.context_words.ContextWords"]
    """<p>A list of context words if specified when you created the custom pattern. If none of these context words are found within the vicinity of the regular expression the data will not be detected as sensitive data.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetCustomEntityTypeResponse:
    out: GetCustomEntityTypeResponse = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("RegexString") is not None:
        out["regex_string"] = data["RegexString"]
    if data.get("ContextWords") is not None:
        import capo_glue.types.context_words

        out["context_words"] = capo_glue.types.context_words._deserialize_aws_json_1_1(
            data["ContextWords"]
        )
    return out
