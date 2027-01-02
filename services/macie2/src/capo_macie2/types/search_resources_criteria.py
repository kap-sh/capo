"""Generated from Smithy shape ``com.amazonaws.macie2#SearchResourcesCriteria``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.search_resources_simple_criterion
    import capo_macie2.types.search_resources_tag_criterion


class SearchResourcesCriteria(TypedDict, closed=True):
    simple_criterion: NotRequired[
        "capo_macie2.types.search_resources_simple_criterion.SearchResourcesSimpleCriterion"
    ]
    """<p>A property-based condition that defines a property, operator, and one or more values for including or excluding resources from the results.</p>"""
    tag_criterion: NotRequired[
        "capo_macie2.types.search_resources_tag_criterion.SearchResourcesTagCriterion"
    ]
    """<p>A tag-based condition that defines an operator and tag keys, tag values, or tag key and value pairs for including or excluding resources from the results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SearchResourcesCriteria) -> dict:
    out: dict = {}
    if "simple_criterion" in value:
        import capo_macie2.types.search_resources_simple_criterion

        out["simpleCriterion"] = (
            capo_macie2.types.search_resources_simple_criterion._serialize_json(
                value["simple_criterion"]
            )
        )
    if "tag_criterion" in value:
        import capo_macie2.types.search_resources_tag_criterion

        out["tagCriterion"] = (
            capo_macie2.types.search_resources_tag_criterion._serialize_json(
                value["tag_criterion"]
            )
        )
    return out
