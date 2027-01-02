"""Generated from Smithy shape ``com.amazonaws.securityhub#BatchUpdateFindingsV2Request``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.integer
    import capo_securityhub.types.metadata_uid_list
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.ocsf_finding_identifier_list


class BatchUpdateFindingsV2Request(TypedDict, closed=True):
    metadata_uids: NotRequired[
        "capo_securityhub.types.metadata_uid_list.MetadataUidList"
    ]
    """<p>The list of finding <code>metadata.uid</code> to indicate findings to update. Finding <code>metadata.uid</code> is a globally unique identifier associated with the finding. Customers cannot use <code>MetadataUids</code> together with <code>FindingIdentifiers</code>.</p>"""
    finding_identifiers: NotRequired[
        "capo_securityhub.types.ocsf_finding_identifier_list.OcsfFindingIdentifierList"
    ]
    """<p>Provides information to identify a specific V2 finding.</p>"""
    comment: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The updated value for a user provided comment about the finding. Minimum character length 1. Maximum character length 512.</p>"""
    severity_id: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>The updated value for the normalized severity identifier. The severity ID is an integer with the allowed enum values [0, 1, 2, 3, 4, 5, 6, 99]. When customer provides the updated severity ID, the string sibling severity will automatically be updated in the finding.</p>"""
    status_id: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>The updated value for the normalized status identifier. The status ID is an integer with the allowed enum values [0, 1, 2, 3, 4, 5, 99]. When customer provides the updated status ID, the string sibling status will automatically be updated in the finding.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchUpdateFindingsV2Request) -> dict:
    out: dict = {}
    if "metadata_uids" in value:
        import capo_securityhub.types.metadata_uid_list

        out["MetadataUids"] = capo_securityhub.types.metadata_uid_list._serialize_json(
            value["metadata_uids"]
        )
    if "finding_identifiers" in value:
        import capo_securityhub.types.ocsf_finding_identifier_list

        out["FindingIdentifiers"] = (
            capo_securityhub.types.ocsf_finding_identifier_list._serialize_json(
                value["finding_identifiers"]
            )
        )
    if "comment" in value:
        out["Comment"] = value["comment"]
    if "severity_id" in value:
        out["SeverityId"] = value["severity_id"]
    if "status_id" in value:
        out["StatusId"] = value["status_id"]
    return out
