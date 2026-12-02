"""Generated from Smithy shape ``com.amazonaws.iam#WorkloadIdentityProviderListEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.arn_type
    import capo_iam.types.date_type
    import capo_iam.types.id_type
    import capo_iam.types.workload_identity_domain_type
    import capo_iam.types.workload_identity_provider_description_type
    import capo_iam.types.workload_identity_provider_name_type
    import capo_iam.types.workload_identity_provider_scheme_type
    import capo_iam.types.workload_identity_provider_scope_type


class WorkloadIdentityProviderListEntry(TypedDict, closed=True):
    arn: "capo_iam.types.arn_type.arnType"
    """<p>The Amazon Resource Name (ARN) specifying the provider. For more information about ARNs, see <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html">Amazon Resource Names (ARNs)</a> in the <i>Amazon Web Services General Reference</i>.</p>"""
    provider_name: "capo_iam.types.workload_identity_provider_name_type.workloadIdentityProviderNameType"
    """<p>The friendly name that identifies the provider.</p>"""
    provider_id: "capo_iam.types.id_type.idType"
    """<p>The unique identifier of the provider, which does not change for the life of the provider. IAM prefixes it with <code>AWPA</code> for an account-scoped provider and <code>AWPO</code> for an organization-scoped provider.</p>"""
    resource_scope: "capo_iam.types.workload_identity_provider_scope_type.workloadIdentityProviderScopeType"
    """<p>The scope the provider was created at.</p>"""
    scheme: "capo_iam.types.workload_identity_provider_scheme_type.workloadIdentityProviderSchemeType"
    """<p>The naming scheme of the identifiers minted under the provider. <code>SPIFFE</code> roots every identifier at the provider's domain, and <code>NONE</code> renders the path alone.</p>"""
    description: NotRequired[
        "capo_iam.types.workload_identity_provider_description_type.workloadIdentityProviderDescriptionType"
    ]
    """<p>The description of the provider. Present only when the provider carries one.</p>"""
    workload_identity_domain: NotRequired[
        "capo_iam.types.workload_identity_domain_type.WorkloadIdentityDomainType"
    ]
    """<p>The rendered naming root of the provider. Present only when a domain is claimed.</p>"""
    create_date: "capo_iam.types.date_type.dateType"
    """<p>The date and time, in ISO 8601 date-time format, when the provider was created.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: WorkloadIdentityProviderListEntry, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}Arn", str(value["arn"])))
    pairs.append((f"{key_prefix}ProviderName", str(value["provider_name"])))
    pairs.append((f"{key_prefix}ProviderId", str(value["provider_id"])))
    import capo_iam.types.workload_identity_provider_scope_type

    capo_iam.types.workload_identity_provider_scope_type.serialize_query(
        value["resource_scope"], pairs, f"{key_prefix}ResourceScope"
    )
    import capo_iam.types.workload_identity_provider_scheme_type

    capo_iam.types.workload_identity_provider_scheme_type.serialize_query(
        value["scheme"], pairs, f"{key_prefix}Scheme"
    )
    if "description" in value:
        pairs.append((f"{key_prefix}Description", str(value["description"])))
    if "workload_identity_domain" in value:
        pairs.append(
            (
                f"{key_prefix}WorkloadIdentityDomain",
                str(value["workload_identity_domain"]),
            )
        )
    import capo_iam.types.date_type

    capo_iam.types.date_type.serialize_query(
        value["create_date"], pairs, f"{key_prefix}CreateDate"
    )


def deserialize_query(el: Element) -> WorkloadIdentityProviderListEntry:
    out: WorkloadIdentityProviderListEntry = {}  # type: ignore[typeddict-item]
    child_arn = el.find("Arn")
    if child_arn is not None:
        out["arn"] = str(child_arn.text or "")
    else:
        out["arn"] = ""
    child_provider_name = el.find("ProviderName")
    if child_provider_name is not None:
        out["provider_name"] = str(child_provider_name.text or "")
    else:
        out["provider_name"] = ""
    child_provider_id = el.find("ProviderId")
    if child_provider_id is not None:
        out["provider_id"] = str(child_provider_id.text or "")
    else:
        out["provider_id"] = ""
    child_resource_scope = el.find("ResourceScope")
    if child_resource_scope is not None:
        import capo_iam.types.workload_identity_provider_scope_type

        out["resource_scope"] = (
            capo_iam.types.workload_identity_provider_scope_type.deserialize_query(
                child_resource_scope
            )
        )
    else:
        import typing

        out["resource_scope"] = typing.cast(
            "capo_iam.types.workload_identity_provider_scope_type.workloadIdentityProviderScopeType",
            "",
        )
    child_scheme = el.find("Scheme")
    if child_scheme is not None:
        import capo_iam.types.workload_identity_provider_scheme_type

        out["scheme"] = (
            capo_iam.types.workload_identity_provider_scheme_type.deserialize_query(
                child_scheme
            )
        )
    else:
        import typing

        out["scheme"] = typing.cast(
            "capo_iam.types.workload_identity_provider_scheme_type.workloadIdentityProviderSchemeType",
            "",
        )
    child_description = el.find("Description")
    if child_description is not None:
        out["description"] = str(child_description.text or "")
    child_workload_identity_domain = el.find("WorkloadIdentityDomain")
    if child_workload_identity_domain is not None:
        out["workload_identity_domain"] = str(child_workload_identity_domain.text or "")
    child_create_date = el.find("CreateDate")
    if child_create_date is not None:
        import capo_iam.types.date_type

        out["create_date"] = capo_iam.types.date_type.deserialize_query(
            child_create_date
        )
    else:
        import datetime

        out["create_date"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    return out
