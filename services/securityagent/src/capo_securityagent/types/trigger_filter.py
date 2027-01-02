"""Generated from Smithy shape ``com.amazonaws.securityagent#TriggerFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.trigger_filter_match_mode
    import capo_securityagent.types.trigger_filter_type
    import capo_securityagent.types.trigger_regex_pattern_list


class TriggerFilter(TypedDict, closed=True):
    type: "capo_securityagent.types.trigger_filter_type.TriggerFilterType"
    """<p>The pull request value to match.</p>"""
    patterns: (
        "capo_securityagent.types.trigger_regex_pattern_list.TriggerRegexPatternList"
    )
    """<p>The regular expressions to match against the value.</p>"""
    match_mode: NotRequired[
        "capo_securityagent.types.trigger_filter_match_mode.TriggerFilterMatchMode"
    ]
    """<p>Whether the value must match the patterns. The default is <code>INCLUDE</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TriggerFilter) -> dict:
    out: dict = {}
    import capo_securityagent.types.trigger_filter_type

    out["type"] = capo_securityagent.types.trigger_filter_type._serialize_json(
        value["type"]
    )
    import capo_securityagent.types.trigger_regex_pattern_list

    out["patterns"] = (
        capo_securityagent.types.trigger_regex_pattern_list._serialize_json(
            value["patterns"]
        )
    )
    if "match_mode" in value:
        import capo_securityagent.types.trigger_filter_match_mode

        out["matchMode"] = (
            capo_securityagent.types.trigger_filter_match_mode._serialize_json(
                value["match_mode"]
            )
        )
    return out


def _deserialize_json(data: dict) -> TriggerFilter:
    out: TriggerFilter = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        import capo_securityagent.types.trigger_filter_type

        out["type"] = capo_securityagent.types.trigger_filter_type._deserialize_json(
            data["type"]
        )
    else:
        import typing

        out["type"] = typing.cast(
            "capo_securityagent.types.trigger_filter_type.TriggerFilterType", ""
        )
    if data.get("patterns") is not None:
        import capo_securityagent.types.trigger_regex_pattern_list

        out["patterns"] = (
            capo_securityagent.types.trigger_regex_pattern_list._deserialize_json(
                data["patterns"]
            )
        )
    else:
        out["patterns"] = []
    if data.get("matchMode") is not None:
        import capo_securityagent.types.trigger_filter_match_mode

        out["match_mode"] = (
            capo_securityagent.types.trigger_filter_match_mode._deserialize_json(
                data["matchMode"]
            )
        )
    return out
