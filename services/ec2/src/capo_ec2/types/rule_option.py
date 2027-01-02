"""Generated from Smithy shape ``com.amazonaws.ec2#RuleOption``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.string_list


class RuleOption(TypedDict, closed=True):
    keyword: NotRequired["capo_ec2.types.string.String"]
    """<p>The Suricata keyword.</p>"""
    settings: NotRequired["capo_ec2.types.string_list.StringList"]
    """<p>The settings for the keyword.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> RuleOption:
    out: RuleOption = {}  # type: ignore[typeddict-item]
    child_keyword = el.find("keyword")
    if child_keyword is not None:
        out["keyword"] = str(child_keyword.text or "")
    child_settings = el.find("settingSet")
    if child_settings is not None:
        import capo_ec2.types.string_list

        out["settings"] = capo_ec2.types.string_list._deserialize_ec2_query(
            child_settings
        )
    return out
