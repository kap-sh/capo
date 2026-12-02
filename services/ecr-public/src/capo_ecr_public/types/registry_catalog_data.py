"""Generated from Smithy shape ``com.amazonaws.ecrpublic#RegistryCatalogData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.registry_description
    import capo_ecr_public.types.registry_display_name
    import capo_ecr_public.types.resource_url


class RegistryCatalogData(TypedDict, closed=True):
    display_name: NotRequired[
        "capo_ecr_public.types.registry_display_name.RegistryDisplayName"
    ]
    """<p>The display name for a public registry. This appears on the Amazon ECR Public Gallery.</p> <important> <p>Only accounts that have the verified account badge can have a registry display name.</p> </important>"""
    description: NotRequired[
        "capo_ecr_public.types.registry_description.RegistryDescription"
    ]
    """<p>The description of the public registry.</p>"""
    logo_url: NotRequired["capo_ecr_public.types.resource_url.ResourceUrl"]
    """<p>The URL of the logo for the public registry.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: RegistryCatalogData) -> dict:
    out: dict = {}
    if "display_name" in value:
        out["displayName"] = value["display_name"]
    if "description" in value:
        out["description"] = value["description"]
    if "logo_url" in value:
        out["logoUrl"] = value["logo_url"]
    return out


def deserialize_aws_json_1_1(data: dict) -> RegistryCatalogData:
    out: RegistryCatalogData = {}  # type: ignore[typeddict-item]
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("logoUrl") is not None:
        out["logo_url"] = data["logoUrl"]
    return out
