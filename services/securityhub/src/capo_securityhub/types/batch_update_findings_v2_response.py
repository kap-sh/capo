"""Generated from Smithy shape ``com.amazonaws.securityhub#BatchUpdateFindingsV2Response``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.batch_update_findings_v2_processed_findings_list
    import capo_securityhub.types.batch_update_findings_v2_unprocessed_findings_list


class BatchUpdateFindingsV2Response(TypedDict, closed=True):
    processed_findings: NotRequired[
        "capo_securityhub.types.batch_update_findings_v2_processed_findings_list.BatchUpdateFindingsV2ProcessedFindingsList"
    ]
    """<p>The list of findings that were updated successfully.</p>"""
    unprocessed_findings: NotRequired[
        "capo_securityhub.types.batch_update_findings_v2_unprocessed_findings_list.BatchUpdateFindingsV2UnprocessedFindingsList"
    ]
    """<p>The list of V2 findings that were not updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchUpdateFindingsV2Response:
    out: BatchUpdateFindingsV2Response = {}  # type: ignore[typeddict-item]
    if data.get("ProcessedFindings") is not None:
        import capo_securityhub.types.batch_update_findings_v2_processed_findings_list

        out["processed_findings"] = (
            capo_securityhub.types.batch_update_findings_v2_processed_findings_list._deserialize_json(
                data["ProcessedFindings"]
            )
        )
    if data.get("UnprocessedFindings") is not None:
        import capo_securityhub.types.batch_update_findings_v2_unprocessed_findings_list

        out["unprocessed_findings"] = (
            capo_securityhub.types.batch_update_findings_v2_unprocessed_findings_list._deserialize_json(
                data["UnprocessedFindings"]
            )
        )
    return out
