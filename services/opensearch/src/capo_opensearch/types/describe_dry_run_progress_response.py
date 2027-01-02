"""Generated from Smithy shape ``com.amazonaws.opensearch#DescribeDryRunProgressResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.domain_status
    import capo_opensearch.types.dry_run_progress_status
    import capo_opensearch.types.dry_run_results


class DescribeDryRunProgressResponse(TypedDict, closed=True):
    dry_run_progress_status: NotRequired[
        "capo_opensearch.types.dry_run_progress_status.DryRunProgressStatus"
    ]
    """<p>The current status of the dry run, including any validation errors.</p>"""
    dry_run_config: NotRequired["capo_opensearch.types.domain_status.DomainStatus"]
    """<p>Details about the changes you're planning to make on the domain.</p>"""
    dry_run_results: NotRequired["capo_opensearch.types.dry_run_results.DryRunResults"]
    """<p>The results of the dry run. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeDryRunProgressResponse:
    out: DescribeDryRunProgressResponse = {}  # type: ignore[typeddict-item]
    if data.get("DryRunProgressStatus") is not None:
        import capo_opensearch.types.dry_run_progress_status

        out["dry_run_progress_status"] = (
            capo_opensearch.types.dry_run_progress_status._deserialize_json(
                data["DryRunProgressStatus"]
            )
        )
    if data.get("DryRunConfig") is not None:
        import capo_opensearch.types.domain_status

        out["dry_run_config"] = capo_opensearch.types.domain_status._deserialize_json(
            data["DryRunConfig"]
        )
    if data.get("DryRunResults") is not None:
        import capo_opensearch.types.dry_run_results

        out["dry_run_results"] = (
            capo_opensearch.types.dry_run_results._deserialize_json(
                data["DryRunResults"]
            )
        )
    return out
