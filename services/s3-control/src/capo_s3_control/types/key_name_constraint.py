"""Generated from Smithy shape ``com.amazonaws.s3control#KeyNameConstraint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3_control.types.non_empty_max_length1024_string_list


class KeyNameConstraint(TypedDict, closed=True):
    match_any_prefix: NotRequired[
        "capo_s3_control.types.non_empty_max_length1024_string_list.NonEmptyMaxLength1024StringList"
    ]
    """<p>If provided, the generated manifest includes objects where the specified string appears at the start of the object key string. Each KeyNameConstraint filter accepts an array of strings with a length of 1 string.</p>"""
    match_any_suffix: NotRequired[
        "capo_s3_control.types.non_empty_max_length1024_string_list.NonEmptyMaxLength1024StringList"
    ]
    """<p>If provided, the generated manifest includes objects where the specified string appears at the end of the object key string. Each KeyNameConstraint filter accepts an array of strings with a length of 1 string.</p>"""
    match_any_substring: NotRequired[
        "capo_s3_control.types.non_empty_max_length1024_string_list.NonEmptyMaxLength1024StringList"
    ]
    """<p>If provided, the generated manifest includes objects where the specified string appears anywhere within the object key string. Each KeyNameConstraint filter accepts an array of strings with a length of 1 string.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: KeyNameConstraint, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    if "match_any_prefix" in value:
        import capo_s3_control.types.non_empty_max_length1024_string_list

        capo_s3_control.types.non_empty_max_length1024_string_list._serialize_xml(
            value["match_any_prefix"], el, "MatchAnyPrefix"
        )
    if "match_any_suffix" in value:
        import capo_s3_control.types.non_empty_max_length1024_string_list

        capo_s3_control.types.non_empty_max_length1024_string_list._serialize_xml(
            value["match_any_suffix"], el, "MatchAnySuffix"
        )
    if "match_any_substring" in value:
        import capo_s3_control.types.non_empty_max_length1024_string_list

        capo_s3_control.types.non_empty_max_length1024_string_list._serialize_xml(
            value["match_any_substring"], el, "MatchAnySubstring"
        )


def _deserialize_xml(el: Element) -> KeyNameConstraint:
    out: KeyNameConstraint = {}  # type: ignore[typeddict-item]
    child_match_any_prefix = el.find("MatchAnyPrefix")
    if child_match_any_prefix is not None:
        import capo_s3_control.types.non_empty_max_length1024_string_list

        out["match_any_prefix"] = (
            capo_s3_control.types.non_empty_max_length1024_string_list._deserialize_xml(
                child_match_any_prefix
            )
        )
    child_match_any_suffix = el.find("MatchAnySuffix")
    if child_match_any_suffix is not None:
        import capo_s3_control.types.non_empty_max_length1024_string_list

        out["match_any_suffix"] = (
            capo_s3_control.types.non_empty_max_length1024_string_list._deserialize_xml(
                child_match_any_suffix
            )
        )
    child_match_any_substring = el.find("MatchAnySubstring")
    if child_match_any_substring is not None:
        import capo_s3_control.types.non_empty_max_length1024_string_list

        out["match_any_substring"] = (
            capo_s3_control.types.non_empty_max_length1024_string_list._deserialize_xml(
                child_match_any_substring
            )
        )
    return out
