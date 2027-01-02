"""Generated from Smithy shape ``com.amazonaws.securityhub#BatchUpdateFindingsV2ProcessedFinding``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.ocsf_finding_identifier


class BatchUpdateFindingsV2ProcessedFinding(TypedDict, closed=True):
    finding_identifier: NotRequired[
        "capo_securityhub.types.ocsf_finding_identifier.OcsfFindingIdentifier"
    ]
    """<p>The finding identifier of a processed finding.</p>"""
    metadata_uid: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The metadata.uid of a processed finding.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchUpdateFindingsV2ProcessedFinding:
    out: BatchUpdateFindingsV2ProcessedFinding = {}  # type: ignore[typeddict-item]
    if data.get("FindingIdentifier") is not None:
        import capo_securityhub.types.ocsf_finding_identifier

        out["finding_identifier"] = (
            capo_securityhub.types.ocsf_finding_identifier._deserialize_json(
                data["FindingIdentifier"]
            )
        )
    if data.get("MetadataUid") is not None:
        out["metadata_uid"] = data["MetadataUid"]
    return out
