"""Generated from Smithy shape ``com.amazonaws.pcaconnectorad#AccessControlEntrySummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_pca_connector_ad.types.access_rights
    import capo_pca_connector_ad.types.display_name
    import capo_pca_connector_ad.types.group_security_identifier
    import capo_pca_connector_ad.types.template_arn


class AccessControlEntrySummary(TypedDict, closed=True):
    group_display_name: NotRequired[
        "capo_pca_connector_ad.types.display_name.DisplayName"
    ]
    """<p>Name of the Active Directory group. This name does not need to match the group name in Active Directory.</p>"""
    group_security_identifier: NotRequired[
        "capo_pca_connector_ad.types.group_security_identifier.GroupSecurityIdentifier"
    ]
    """<p>Security identifier (SID) of the group object from Active Directory. The SID starts with "S-".</p>"""
    access_rights: NotRequired["capo_pca_connector_ad.types.access_rights.AccessRights"]
    """<p>Allow or deny an Active Directory group from enrolling and autoenrolling certificates issued against a template.</p>"""
    template_arn: NotRequired["capo_pca_connector_ad.types.template_arn.TemplateArn"]
    """<p>The Amazon Resource Name (ARN) that was returned when you called <a href="https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateTemplate.html">CreateTemplate</a>. </p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The date and time that the Access Control Entry was created.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The date and time that the Access Control Entry was updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AccessControlEntrySummary:
    out: AccessControlEntrySummary = {}  # type: ignore[typeddict-item]
    if data.get("GroupDisplayName") is not None:
        out["group_display_name"] = data["GroupDisplayName"]
    if data.get("GroupSecurityIdentifier") is not None:
        out["group_security_identifier"] = data["GroupSecurityIdentifier"]
    if data.get("AccessRights") is not None:
        import capo_pca_connector_ad.types.access_rights

        out["access_rights"] = (
            capo_pca_connector_ad.types.access_rights._deserialize_json(
                data["AccessRights"]
            )
        )
    if data.get("TemplateArn") is not None:
        out["template_arn"] = data["TemplateArn"]
    if data.get("CreatedAt") is not None:
        import capo_pca_connector_ad.types._prelude.timestamp

        out["created_at"] = (
            capo_pca_connector_ad.types._prelude.timestamp._deserialize_json(
                data["CreatedAt"]
            )
        )
    if data.get("UpdatedAt") is not None:
        import capo_pca_connector_ad.types._prelude.timestamp

        out["updated_at"] = (
            capo_pca_connector_ad.types._prelude.timestamp._deserialize_json(
                data["UpdatedAt"]
            )
        )
    return out
