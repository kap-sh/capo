"""Generated from Smithy shape ``com.amazonaws.securityhub#BatchUpdateFindingsV2UnprocessedFinding``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.batch_update_findings_v2_unprocessed_finding_error_code
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.ocsf_finding_identifier


class BatchUpdateFindingsV2UnprocessedFinding(TypedDict, closed=True):
    finding_identifier: NotRequired[
        "capo_securityhub.types.ocsf_finding_identifier.OcsfFindingIdentifier"
    ]
    """<p>The finding identifier of an unprocessed finding.</p>"""
    metadata_uid: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The metadata.uid of an unprocessed finding.</p>"""
    error_code: NotRequired[
        "capo_securityhub.types.batch_update_findings_v2_unprocessed_finding_error_code.BatchUpdateFindingsV2UnprocessedFindingErrorCode"
    ]
    """<p>Indicates the specific type of error preventing successful processing of a finding during a batch update operation.</p>"""
    error_message: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>A detailed description of why a finding could not be processed during a batch update operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchUpdateFindingsV2UnprocessedFinding:
    out: BatchUpdateFindingsV2UnprocessedFinding = {}  # type: ignore[typeddict-item]
    if data.get("FindingIdentifier") is not None:
        import capo_securityhub.types.ocsf_finding_identifier

        out["finding_identifier"] = (
            capo_securityhub.types.ocsf_finding_identifier._deserialize_json(
                data["FindingIdentifier"]
            )
        )
    if data.get("MetadataUid") is not None:
        out["metadata_uid"] = data["MetadataUid"]
    if data.get("ErrorCode") is not None:
        import capo_securityhub.types.batch_update_findings_v2_unprocessed_finding_error_code

        out["error_code"] = (
            capo_securityhub.types.batch_update_findings_v2_unprocessed_finding_error_code._deserialize_json(
                data["ErrorCode"]
            )
        )
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out
