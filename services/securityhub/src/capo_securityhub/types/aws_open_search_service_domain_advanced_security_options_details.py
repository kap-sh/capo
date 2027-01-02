"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsOpenSearchServiceDomainAdvancedSecurityOptionsDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.aws_open_search_service_domain_master_user_options_details
    import capo_securityhub.types.boolean


class AwsOpenSearchServiceDomainAdvancedSecurityOptionsDetails(TypedDict, closed=True):
    enabled: NotRequired["capo_securityhub.types.boolean.Boolean"]
    """<p>Enables fine-grained access control. </p>"""
    internal_user_database_enabled: NotRequired[
        "capo_securityhub.types.boolean.Boolean"
    ]
    """<p>Enables the internal user database. </p>"""
    master_user_options: NotRequired[
        "capo_securityhub.types.aws_open_search_service_domain_master_user_options_details.AwsOpenSearchServiceDomainMasterUserOptionsDetails"
    ]
    """<p>Specifies information about the master user of the domain. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(
    value: AwsOpenSearchServiceDomainAdvancedSecurityOptionsDetails,
) -> dict:
    out: dict = {}
    if "enabled" in value:
        out["Enabled"] = value["enabled"]
    if "internal_user_database_enabled" in value:
        out["InternalUserDatabaseEnabled"] = value["internal_user_database_enabled"]
    if "master_user_options" in value:
        import capo_securityhub.types.aws_open_search_service_domain_master_user_options_details

        out["MasterUserOptions"] = (
            capo_securityhub.types.aws_open_search_service_domain_master_user_options_details._serialize_json(
                value["master_user_options"]
            )
        )
    return out


def _deserialize_json(
    data: dict,
) -> AwsOpenSearchServiceDomainAdvancedSecurityOptionsDetails:
    out: AwsOpenSearchServiceDomainAdvancedSecurityOptionsDetails = {}  # type: ignore[typeddict-item]
    if data.get("Enabled") is not None:
        out["enabled"] = data["Enabled"]
    if data.get("InternalUserDatabaseEnabled") is not None:
        out["internal_user_database_enabled"] = data["InternalUserDatabaseEnabled"]
    if data.get("MasterUserOptions") is not None:
        import capo_securityhub.types.aws_open_search_service_domain_master_user_options_details

        out["master_user_options"] = (
            capo_securityhub.types.aws_open_search_service_domain_master_user_options_details._deserialize_json(
                data["MasterUserOptions"]
            )
        )
    return out
