"""Generated from Smithy shape ``com.amazonaws.macie2#SearchResourcesTagCriterion``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__list_of_search_resources_tag_criterion_pair
    import capo_macie2.types.search_resources_comparator


class SearchResourcesTagCriterion(TypedDict, closed=True):
    comparator: NotRequired[
        "capo_macie2.types.search_resources_comparator.SearchResourcesComparator"
    ]
    """<p>The operator to use in the condition. Valid values are EQ (equals) and NE (not equals).</p>"""
    tag_values: NotRequired[
        "capo_macie2.types.__list_of_search_resources_tag_criterion_pair.__listOfSearchResourcesTagCriterionPair"
    ]
    """<p>The tag keys, tag values, or tag key and value pairs to use in the condition.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SearchResourcesTagCriterion) -> dict:
    out: dict = {}
    if "comparator" in value:
        import capo_macie2.types.search_resources_comparator

        out["comparator"] = (
            capo_macie2.types.search_resources_comparator._serialize_json(
                value["comparator"]
            )
        )
    if "tag_values" in value:
        import capo_macie2.types.__list_of_search_resources_tag_criterion_pair

        out["tagValues"] = (
            capo_macie2.types.__list_of_search_resources_tag_criterion_pair._serialize_json(
                value["tag_values"]
            )
        )
    return out
