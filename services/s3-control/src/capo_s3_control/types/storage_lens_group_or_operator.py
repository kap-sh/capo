"""Generated from Smithy shape ``com.amazonaws.s3control#StorageLensGroupOrOperator``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3_control.types.match_any_prefix
    import capo_s3_control.types.match_any_suffix
    import capo_s3_control.types.match_any_tag
    import capo_s3_control.types.match_object_age
    import capo_s3_control.types.match_object_size


class StorageLensGroupOrOperator(TypedDict, closed=True):
    match_any_prefix: NotRequired[
        "capo_s3_control.types.match_any_prefix.MatchAnyPrefix"
    ]
    """<p> Filters objects that match any of the specified prefixes. </p>"""
    match_any_suffix: NotRequired[
        "capo_s3_control.types.match_any_suffix.MatchAnySuffix"
    ]
    """<p> Filters objects that match any of the specified suffixes. </p>"""
    match_any_tag: NotRequired["capo_s3_control.types.match_any_tag.MatchAnyTag"]
    """<p> Filters objects that match any of the specified S3 object tags. </p>"""
    match_object_age: NotRequired[
        "capo_s3_control.types.match_object_age.MatchObjectAge"
    ]
    """<p> Filters objects that match the specified object age range. </p>"""
    match_object_size: NotRequired[
        "capo_s3_control.types.match_object_size.MatchObjectSize"
    ]
    """<p> Filters objects that match the specified object size range. </p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: StorageLensGroupOrOperator, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    if "match_any_prefix" in value:
        import capo_s3_control.types.match_any_prefix

        capo_s3_control.types.match_any_prefix._serialize_xml(
            value["match_any_prefix"], el, "MatchAnyPrefix"
        )
    if "match_any_suffix" in value:
        import capo_s3_control.types.match_any_suffix

        capo_s3_control.types.match_any_suffix._serialize_xml(
            value["match_any_suffix"], el, "MatchAnySuffix"
        )
    if "match_any_tag" in value:
        import capo_s3_control.types.match_any_tag

        capo_s3_control.types.match_any_tag._serialize_xml(
            value["match_any_tag"], el, "MatchAnyTag"
        )
    if "match_object_age" in value:
        import capo_s3_control.types.match_object_age

        capo_s3_control.types.match_object_age._serialize_xml(
            value["match_object_age"], el, "MatchObjectAge"
        )
    if "match_object_size" in value:
        import capo_s3_control.types.match_object_size

        capo_s3_control.types.match_object_size._serialize_xml(
            value["match_object_size"], el, "MatchObjectSize"
        )


def _deserialize_xml(el: Element) -> StorageLensGroupOrOperator:
    out: StorageLensGroupOrOperator = {}  # type: ignore[typeddict-item]
    child_match_any_prefix = el.find("MatchAnyPrefix")
    if child_match_any_prefix is not None:
        import capo_s3_control.types.match_any_prefix

        out["match_any_prefix"] = (
            capo_s3_control.types.match_any_prefix._deserialize_xml(
                child_match_any_prefix
            )
        )
    child_match_any_suffix = el.find("MatchAnySuffix")
    if child_match_any_suffix is not None:
        import capo_s3_control.types.match_any_suffix

        out["match_any_suffix"] = (
            capo_s3_control.types.match_any_suffix._deserialize_xml(
                child_match_any_suffix
            )
        )
    child_match_any_tag = el.find("MatchAnyTag")
    if child_match_any_tag is not None:
        import capo_s3_control.types.match_any_tag

        out["match_any_tag"] = capo_s3_control.types.match_any_tag._deserialize_xml(
            child_match_any_tag
        )
    child_match_object_age = el.find("MatchObjectAge")
    if child_match_object_age is not None:
        import capo_s3_control.types.match_object_age

        out["match_object_age"] = (
            capo_s3_control.types.match_object_age._deserialize_xml(
                child_match_object_age
            )
        )
    child_match_object_size = el.find("MatchObjectSize")
    if child_match_object_size is not None:
        import capo_s3_control.types.match_object_size

        out["match_object_size"] = (
            capo_s3_control.types.match_object_size._deserialize_xml(
                child_match_object_size
            )
        )
    return out
