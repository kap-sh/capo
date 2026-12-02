"""Generated from Smithy shape ``com.amazonaws.ecrpublic#RepositoryCatalogData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.about_text
    import capo_ecr_public.types.architecture_list
    import capo_ecr_public.types.badge_list
    import capo_ecr_public.types.category_list
    import capo_ecr_public.types.marketplace_certified
    import capo_ecr_public.types.operating_system_list
    import capo_ecr_public.types.repository_artifact_type_list
    import capo_ecr_public.types.repository_description
    import capo_ecr_public.types.resource_url
    import capo_ecr_public.types.usage_text


class RepositoryCatalogData(TypedDict, closed=True):
    description: NotRequired[
        "capo_ecr_public.types.repository_description.RepositoryDescription"
    ]
    """<p>The short description of the repository.</p>"""
    architectures: NotRequired[
        "capo_ecr_public.types.architecture_list.ArchitectureList"
    ]
    """<p>The architecture tags that are associated with the repository.</p> <note> <p>Only supported operating system tags appear publicly in the Amazon ECR Public Gallery. For more information, see <code>RepositoryCatalogDataInput</code>.</p> </note>"""
    operating_systems: NotRequired[
        "capo_ecr_public.types.operating_system_list.OperatingSystemList"
    ]
    """<p>The operating system tags that are associated with the repository.</p> <note> <p>Only supported operating system tags appear publicly in the Amazon ECR Public Gallery. For more information, see <code>RepositoryCatalogDataInput</code>.</p> </note>"""
    logo_url: NotRequired["capo_ecr_public.types.resource_url.ResourceUrl"]
    """<p>The URL that contains the logo that's associated with the repository.</p>"""
    about_text: NotRequired["capo_ecr_public.types.about_text.AboutText"]
    """<p>The longform description of the contents of the repository. This text appears in the repository details on the Amazon ECR Public Gallery.</p>"""
    usage_text: NotRequired["capo_ecr_public.types.usage_text.UsageText"]
    """<p>The longform usage details of the contents of the repository. The usage text provides context for users of the repository.</p>"""
    marketplace_certified: NotRequired[
        "capo_ecr_public.types.marketplace_certified.MarketplaceCertified"
    ]
    """<p>Indicates whether the repository is certified by Amazon Web Services Marketplace.</p>"""
    categories: NotRequired["capo_ecr_public.types.category_list.CategoryList"]
    """<p>The categories that the repository belongs to in the Amazon ECR Public Gallery.</p>"""
    badges: NotRequired["capo_ecr_public.types.badge_list.BadgeList"]
    """<p>The badges that apply to the repository, such as <code>FIPS</code> or <code>SBOM</code>.</p>"""
    artifact_types: NotRequired[
        "capo_ecr_public.types.repository_artifact_type_list.RepositoryArtifactTypeList"
    ]
    """<p>The types of artifacts that the repository contains, such as <code>IMAGE</code> or <code>HELM</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: RepositoryCatalogData) -> dict:
    out: dict = {}
    if "description" in value:
        out["description"] = value["description"]
    if "architectures" in value:
        import capo_ecr_public.types.architecture_list

        out["architectures"] = (
            capo_ecr_public.types.architecture_list.serialize_aws_json_1_1(
                value["architectures"]
            )
        )
    if "operating_systems" in value:
        import capo_ecr_public.types.operating_system_list

        out["operatingSystems"] = (
            capo_ecr_public.types.operating_system_list.serialize_aws_json_1_1(
                value["operating_systems"]
            )
        )
    if "logo_url" in value:
        out["logoUrl"] = value["logo_url"]
    if "about_text" in value:
        out["aboutText"] = value["about_text"]
    if "usage_text" in value:
        out["usageText"] = value["usage_text"]
    if "marketplace_certified" in value:
        out["marketplaceCertified"] = value["marketplace_certified"]
    if "categories" in value:
        import capo_ecr_public.types.category_list

        out["categories"] = capo_ecr_public.types.category_list.serialize_aws_json_1_1(
            value["categories"]
        )
    if "badges" in value:
        import capo_ecr_public.types.badge_list

        out["badges"] = capo_ecr_public.types.badge_list.serialize_aws_json_1_1(
            value["badges"]
        )
    if "artifact_types" in value:
        import capo_ecr_public.types.repository_artifact_type_list

        out["artifactTypes"] = (
            capo_ecr_public.types.repository_artifact_type_list.serialize_aws_json_1_1(
                value["artifact_types"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> RepositoryCatalogData:
    out: RepositoryCatalogData = {}  # type: ignore[typeddict-item]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("architectures") is not None:
        import capo_ecr_public.types.architecture_list

        out["architectures"] = (
            capo_ecr_public.types.architecture_list.deserialize_aws_json_1_1(
                data["architectures"]
            )
        )
    if data.get("operatingSystems") is not None:
        import capo_ecr_public.types.operating_system_list

        out["operating_systems"] = (
            capo_ecr_public.types.operating_system_list.deserialize_aws_json_1_1(
                data["operatingSystems"]
            )
        )
    if data.get("logoUrl") is not None:
        out["logo_url"] = data["logoUrl"]
    if data.get("aboutText") is not None:
        out["about_text"] = data["aboutText"]
    if data.get("usageText") is not None:
        out["usage_text"] = data["usageText"]
    if data.get("marketplaceCertified") is not None:
        out["marketplace_certified"] = data["marketplaceCertified"]
    if data.get("categories") is not None:
        import capo_ecr_public.types.category_list

        out["categories"] = (
            capo_ecr_public.types.category_list.deserialize_aws_json_1_1(
                data["categories"]
            )
        )
    if data.get("badges") is not None:
        import capo_ecr_public.types.badge_list

        out["badges"] = capo_ecr_public.types.badge_list.deserialize_aws_json_1_1(
            data["badges"]
        )
    if data.get("artifactTypes") is not None:
        import capo_ecr_public.types.repository_artifact_type_list

        out["artifact_types"] = (
            capo_ecr_public.types.repository_artifact_type_list.deserialize_aws_json_1_1(
                data["artifactTypes"]
            )
        )
    return out
