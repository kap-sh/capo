"""Generated from Smithy shape ``com.amazonaws.codegurureviewer#RuleMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeguru_reviewer.types.long_description
    import capo_codeguru_reviewer.types.rule_id
    import capo_codeguru_reviewer.types.rule_name
    import capo_codeguru_reviewer.types.rule_tags
    import capo_codeguru_reviewer.types.short_description


class RuleMetadata(TypedDict, closed=True):
    rule_id: NotRequired["capo_codeguru_reviewer.types.rule_id.RuleId"]
    """<p>The ID of the rule.</p>"""
    rule_name: NotRequired["capo_codeguru_reviewer.types.rule_name.RuleName"]
    """<p>The name of the rule.</p>"""
    short_description: NotRequired[
        "capo_codeguru_reviewer.types.short_description.ShortDescription"
    ]
    """<p>A short description of the rule.</p>"""
    long_description: NotRequired[
        "capo_codeguru_reviewer.types.long_description.LongDescription"
    ]
    """<p>A long description of the rule.</p>"""
    rule_tags: NotRequired["capo_codeguru_reviewer.types.rule_tags.RuleTags"]
    """<p>Tags that are associated with the rule.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RuleMetadata:
    out: RuleMetadata = {}  # type: ignore[typeddict-item]
    if data.get("RuleId") is not None:
        out["rule_id"] = data["RuleId"]
    if data.get("RuleName") is not None:
        out["rule_name"] = data["RuleName"]
    if data.get("ShortDescription") is not None:
        out["short_description"] = data["ShortDescription"]
    if data.get("LongDescription") is not None:
        out["long_description"] = data["LongDescription"]
    if data.get("RuleTags") is not None:
        import capo_codeguru_reviewer.types.rule_tags

        out["rule_tags"] = capo_codeguru_reviewer.types.rule_tags._deserialize_json(
            data["RuleTags"]
        )
    return out
