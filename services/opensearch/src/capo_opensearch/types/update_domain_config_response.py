"""Generated from Smithy shape ``com.amazonaws.opensearch#UpdateDomainConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_opensearch.errors import DeserializationError

if TYPE_CHECKING:
    import capo_opensearch.types.domain_config
    import capo_opensearch.types.dry_run_progress_status
    import capo_opensearch.types.dry_run_results


class UpdateDomainConfigResponse(TypedDict, closed=True):
    domain_config: "capo_opensearch.types.domain_config.DomainConfig"
    """<p>The status of the updated domain.</p>"""
    dry_run_results: NotRequired["capo_opensearch.types.dry_run_results.DryRunResults"]
    """<p>Results of the dry run performed in the update domain request.</p>"""
    dry_run_progress_status: NotRequired[
        "capo_opensearch.types.dry_run_progress_status.DryRunProgressStatus"
    ]
    """<p>The status of the dry run being performed on the domain, if any.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateDomainConfigResponse:
    out: UpdateDomainConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("DomainConfig") is not None:
        import capo_opensearch.types.domain_config

        out["domain_config"] = capo_opensearch.types.domain_config._deserialize_json(
            data["DomainConfig"]
        )
    else:
        raise DeserializationError("UpdateDomainConfigResponse.domain_config required")
    if data.get("DryRunResults") is not None:
        import capo_opensearch.types.dry_run_results

        out["dry_run_results"] = (
            capo_opensearch.types.dry_run_results._deserialize_json(
                data["DryRunResults"]
            )
        )
    if data.get("DryRunProgressStatus") is not None:
        import capo_opensearch.types.dry_run_progress_status

        out["dry_run_progress_status"] = (
            capo_opensearch.types.dry_run_progress_status._deserialize_json(
                data["DryRunProgressStatus"]
            )
        )
    return out
