"""Generated from Smithy shape ``com.amazonaws.kendra#UpdateFeaturedResultsSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.featured_results_set


class UpdateFeaturedResultsSetResponse(TypedDict, closed=True):
    featured_results_set: NotRequired[
        "capo_kendra.types.featured_results_set.FeaturedResultsSet"
    ]
    """<p>Information on the set of featured results. This includes the identifier of the featured results set, whether the featured results set is active or inactive, when the featured results set was last updated, and more.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateFeaturedResultsSetResponse:
    out: UpdateFeaturedResultsSetResponse = {}  # type: ignore[typeddict-item]
    if data.get("FeaturedResultsSet") is not None:
        import capo_kendra.types.featured_results_set

        out["featured_results_set"] = (
            capo_kendra.types.featured_results_set._deserialize_aws_json_1_1(
                data["FeaturedResultsSet"]
            )
        )
    return out
