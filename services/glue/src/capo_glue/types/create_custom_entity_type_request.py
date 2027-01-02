"""Generated from Smithy shape ``com.amazonaws.glue#CreateCustomEntityTypeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.context_words
    import capo_glue.types.name_string
    import capo_glue.types.tags_map


class CreateCustomEntityTypeRequest(TypedDict, closed=True):
    name: "capo_glue.types.name_string.NameString"
    """<p>A name for the custom pattern that allows it to be retrieved or deleted later. This name must be unique per Amazon Web Services account.</p>"""
    regex_string: "capo_glue.types.name_string.NameString"
    """<p>A regular expression string that is used for detecting sensitive data in a custom pattern.</p>"""
    context_words: NotRequired["capo_glue.types.context_words.ContextWords"]
    """<p>A list of context words. If none of these context words are found within the vicinity of the regular expression the data will not be detected as sensitive data.</p> <p>If no context words are passed only a regular expression is checked.</p>"""
    tags: NotRequired["capo_glue.types.tags_map.TagsMap"]
    """<p>A list of tags applied to the custom entity type.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateCustomEntityTypeRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    out["RegexString"] = value["regex_string"]
    if "context_words" in value:
        import capo_glue.types.context_words

        out["ContextWords"] = capo_glue.types.context_words._serialize_aws_json_1_1(
            value["context_words"]
        )
    if "tags" in value:
        import capo_glue.types.tags_map

        out["Tags"] = capo_glue.types.tags_map._serialize_aws_json_1_1(value["tags"])
    return out
