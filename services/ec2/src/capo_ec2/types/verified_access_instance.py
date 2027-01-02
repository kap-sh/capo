"""Generated from Smithy shape ``com.amazonaws.ec2#VerifiedAccessInstance``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.string
    import capo_ec2.types.tag_list
    import capo_ec2.types.verified_access_instance_custom_sub_domain
    import capo_ec2.types.verified_access_trust_provider_condensed_list


class VerifiedAccessInstance(TypedDict, closed=True):
    verified_access_instance_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Amazon Web Services Verified Access instance.</p>"""
    description: NotRequired["capo_ec2.types.string.String"]
    """<p>A description for the Amazon Web Services Verified Access instance.</p>"""
    verified_access_trust_providers: NotRequired[
        "capo_ec2.types.verified_access_trust_provider_condensed_list.VerifiedAccessTrustProviderCondensedList"
    ]
    """<p>The IDs of the Amazon Web Services Verified Access trust providers.</p>"""
    creation_time: NotRequired["capo_ec2.types.string.String"]
    """<p>The creation time.</p>"""
    last_updated_time: NotRequired["capo_ec2.types.string.String"]
    """<p>The last updated time.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>The tags.</p>"""
    fips_enabled: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether support for Federal Information Processing Standards (FIPS) is enabled on the instance.</p>"""
    cidr_endpoints_custom_sub_domain: NotRequired[
        "capo_ec2.types.verified_access_instance_custom_sub_domain.VerifiedAccessInstanceCustomSubDomain"
    ]
    """<p>The custom subdomain.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VerifiedAccessInstance:
    out: VerifiedAccessInstance = {}  # type: ignore[typeddict-item]
    child_verified_access_instance_id = el.find("verifiedAccessInstanceId")
    if child_verified_access_instance_id is not None:
        out["verified_access_instance_id"] = str(
            child_verified_access_instance_id.text or ""
        )
    child_description = el.find("description")
    if child_description is not None:
        out["description"] = str(child_description.text or "")
    child_verified_access_trust_providers = el.find("verifiedAccessTrustProviderSet")
    if child_verified_access_trust_providers is not None:
        import capo_ec2.types.verified_access_trust_provider_condensed_list

        out["verified_access_trust_providers"] = (
            capo_ec2.types.verified_access_trust_provider_condensed_list._deserialize_ec2_query(
                child_verified_access_trust_providers
            )
        )
    child_creation_time = el.find("creationTime")
    if child_creation_time is not None:
        out["creation_time"] = str(child_creation_time.text or "")
    child_last_updated_time = el.find("lastUpdatedTime")
    if child_last_updated_time is not None:
        out["last_updated_time"] = str(child_last_updated_time.text or "")
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    child_fips_enabled = el.find("fipsEnabled")
    if child_fips_enabled is not None:
        out["fips_enabled"] = (child_fips_enabled.text or "").lower() == "true"
    child_cidr_endpoints_custom_sub_domain = el.find("cidrEndpointsCustomSubDomain")
    if child_cidr_endpoints_custom_sub_domain is not None:
        import capo_ec2.types.verified_access_instance_custom_sub_domain

        out["cidr_endpoints_custom_sub_domain"] = (
            capo_ec2.types.verified_access_instance_custom_sub_domain._deserialize_ec2_query(
                child_cidr_endpoints_custom_sub_domain
            )
        )
    return out
