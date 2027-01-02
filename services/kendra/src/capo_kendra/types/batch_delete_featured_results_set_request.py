"""Generated from Smithy shape ``com.amazonaws.kendra#BatchDeleteFeaturedResultsSetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.featured_results_set_id_list
    import capo_kendra.types.index_id


class BatchDeleteFeaturedResultsSetRequest(TypedDict, closed=True):
    index_id: "capo_kendra.types.index_id.IndexId"
    """<p>The identifier of the index used for featuring results.</p>"""
    featured_results_set_ids: (
        "capo_kendra.types.featured_results_set_id_list.FeaturedResultsSetIdList"
    )
    """<p>The identifiers of the featured results sets that you want to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchDeleteFeaturedResultsSetRequest) -> dict:
    out: dict = {}
    out["IndexId"] = value["index_id"]
    import capo_kendra.types.featured_results_set_id_list

    out["FeaturedResultsSetIds"] = (
        capo_kendra.types.featured_results_set_id_list._serialize_aws_json_1_1(
            value["featured_results_set_ids"]
        )
    )
    return out
