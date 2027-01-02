"""Generated from Smithy shape ``com.amazonaws.s3#IntelligentTieringFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3.types.intelligent_tiering_and_operator
    import capo_s3.types.prefix
    import capo_s3.types.tag

IntelligentTieringFilter = TypedDict(
    "IntelligentTieringFilter",
    {
        "prefix": NotRequired["capo_s3.types.prefix.Prefix"],
        "tag": NotRequired["capo_s3.types.tag.Tag"],
        "and": NotRequired[
            "capo_s3.types.intelligent_tiering_and_operator.IntelligentTieringAndOperator"
        ],
    },
    closed=True,
)


# --- restXml ser/de ---
def _serialize_xml(value: IntelligentTieringFilter, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    if "prefix" in value:
        SubElement(el, "Prefix").text = str(value["prefix"])
    if "tag" in value:
        import capo_s3.types.tag

        capo_s3.types.tag._serialize_xml(value["tag"], el, "Tag")
    if "and" in value:
        import capo_s3.types.intelligent_tiering_and_operator

        capo_s3.types.intelligent_tiering_and_operator._serialize_xml(
            value["and"], el, "And"
        )


def _deserialize_xml(el: Element) -> IntelligentTieringFilter:
    out: IntelligentTieringFilter = {}  # type: ignore[typeddict-item]
    child_prefix = el.find("Prefix")
    if child_prefix is not None:
        out["prefix"] = str(child_prefix.text or "")
    child_tag = el.find("Tag")
    if child_tag is not None:
        import capo_s3.types.tag

        out["tag"] = capo_s3.types.tag._deserialize_xml(child_tag)
    child_and = el.find("And")
    if child_and is not None:
        import capo_s3.types.intelligent_tiering_and_operator

        out["and"] = capo_s3.types.intelligent_tiering_and_operator._deserialize_xml(
            child_and
        )
    return out
