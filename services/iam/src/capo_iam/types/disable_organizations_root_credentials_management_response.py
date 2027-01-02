"""Generated from Smithy shape ``com.amazonaws.iam#DisableOrganizationsRootCredentialsManagementResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.features_list_type
    import capo_iam.types.organization_id_type


class DisableOrganizationsRootCredentialsManagementResponse(TypedDict, closed=True):
    organization_id: NotRequired[
        "capo_iam.types.organization_id_type.OrganizationIdType"
    ]
    """<p>The unique identifier (ID) of an organization.</p>"""
    enabled_features: NotRequired["capo_iam.types.features_list_type.FeaturesListType"]
    """<p>The features enabled for centralized root access for member accounts in your organization.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(
    el: Element,
) -> DisableOrganizationsRootCredentialsManagementResponse:
    out: DisableOrganizationsRootCredentialsManagementResponse = {}  # type: ignore[typeddict-item]
    child_organization_id = el.find("OrganizationId")
    if child_organization_id is not None:
        out["organization_id"] = str(child_organization_id.text or "")
    child_enabled_features = el.find("EnabledFeatures")
    if child_enabled_features is not None:
        import capo_iam.types.features_list_type

        out["enabled_features"] = capo_iam.types.features_list_type._deserialize_query(
            child_enabled_features
        )
    return out
