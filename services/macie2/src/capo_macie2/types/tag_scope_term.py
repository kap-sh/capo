"""Generated from Smithy shape ``com.amazonaws.macie2#TagScopeTerm``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__list_of_tag_value_pair
    import capo_macie2.types.__string
    import capo_macie2.types.job_comparator
    import capo_macie2.types.tag_target


class TagScopeTerm(TypedDict, closed=True):
    comparator: NotRequired["capo_macie2.types.job_comparator.JobComparator"]
    """<p>The operator to use in the condition. Valid values are EQ (equals) or NE (not equals).</p>"""
    key: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The object property to use in the condition. The only valid value is TAG.</p>"""
    tag_values: NotRequired[
        "capo_macie2.types.__list_of_tag_value_pair.__listOfTagValuePair"
    ]
    """<p>The tag keys or tag key and value pairs to use in the condition. To specify only tag keys in a condition, specify the keys in this array and set the value for each associated tag value to an empty string.</p>"""
    target: NotRequired["capo_macie2.types.tag_target.TagTarget"]
    """<p>The type of object to apply the condition to.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagScopeTerm) -> dict:
    out: dict = {}
    if "comparator" in value:
        import capo_macie2.types.job_comparator

        out["comparator"] = capo_macie2.types.job_comparator._serialize_json(
            value["comparator"]
        )
    if "key" in value:
        out["key"] = value["key"]
    if "tag_values" in value:
        import capo_macie2.types.__list_of_tag_value_pair

        out["tagValues"] = capo_macie2.types.__list_of_tag_value_pair._serialize_json(
            value["tag_values"]
        )
    if "target" in value:
        import capo_macie2.types.tag_target

        out["target"] = capo_macie2.types.tag_target._serialize_json(value["target"])
    return out


def _deserialize_json(data: dict) -> TagScopeTerm:
    out: TagScopeTerm = {}  # type: ignore[typeddict-item]
    if data.get("comparator") is not None:
        import capo_macie2.types.job_comparator

        out["comparator"] = capo_macie2.types.job_comparator._deserialize_json(
            data["comparator"]
        )
    if data.get("key") is not None:
        out["key"] = data["key"]
    if data.get("tagValues") is not None:
        import capo_macie2.types.__list_of_tag_value_pair

        out["tag_values"] = (
            capo_macie2.types.__list_of_tag_value_pair._deserialize_json(
                data["tagValues"]
            )
        )
    if data.get("target") is not None:
        import capo_macie2.types.tag_target

        out["target"] = capo_macie2.types.tag_target._deserialize_json(data["target"])
    return out
