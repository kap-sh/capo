"""Generated from Smithy shape ``com.amazonaws.securityhub#BatchUpdateFindingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.aws_security_finding_identifier_list
    import capo_securityhub.types.batch_update_findings_unprocessed_findings_list


class BatchUpdateFindingsResponse(TypedDict, closed=True):
    processed_findings: NotRequired[
        "capo_securityhub.types.aws_security_finding_identifier_list.AwsSecurityFindingIdentifierList"
    ]
    """<p>The list of findings that were updated successfully.</p>"""
    unprocessed_findings: NotRequired[
        "capo_securityhub.types.batch_update_findings_unprocessed_findings_list.BatchUpdateFindingsUnprocessedFindingsList"
    ]
    """<p>The list of findings that were not updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchUpdateFindingsResponse:
    out: BatchUpdateFindingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ProcessedFindings") is not None:
        import capo_securityhub.types.aws_security_finding_identifier_list

        out["processed_findings"] = (
            capo_securityhub.types.aws_security_finding_identifier_list._deserialize_json(
                data["ProcessedFindings"]
            )
        )
    if data.get("UnprocessedFindings") is not None:
        import capo_securityhub.types.batch_update_findings_unprocessed_findings_list

        out["unprocessed_findings"] = (
            capo_securityhub.types.batch_update_findings_unprocessed_findings_list._deserialize_json(
                data["UnprocessedFindings"]
            )
        )
    return out
