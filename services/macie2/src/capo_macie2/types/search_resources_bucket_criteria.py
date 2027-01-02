"""Generated from Smithy shape ``com.amazonaws.macie2#SearchResourcesBucketCriteria``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.search_resources_criteria_block


class SearchResourcesBucketCriteria(TypedDict, closed=True):
    excludes: NotRequired[
        "capo_macie2.types.search_resources_criteria_block.SearchResourcesCriteriaBlock"
    ]
    """<p>The property- and tag-based conditions that determine which buckets to exclude from the results.</p>"""
    includes: NotRequired[
        "capo_macie2.types.search_resources_criteria_block.SearchResourcesCriteriaBlock"
    ]
    """<p>The property- and tag-based conditions that determine which buckets to include in the results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SearchResourcesBucketCriteria) -> dict:
    out: dict = {}
    if "excludes" in value:
        import capo_macie2.types.search_resources_criteria_block

        out["excludes"] = (
            capo_macie2.types.search_resources_criteria_block._serialize_json(
                value["excludes"]
            )
        )
    if "includes" in value:
        import capo_macie2.types.search_resources_criteria_block

        out["includes"] = (
            capo_macie2.types.search_resources_criteria_block._serialize_json(
                value["includes"]
            )
        )
    return out
