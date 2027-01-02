"""Generated from Smithy shape ``com.amazonaws.ecrpublic#PutRegistryCatalogDataRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.logo_image_blob
    import capo_ecr_public.types.registry_description
    import capo_ecr_public.types.registry_display_name


class PutRegistryCatalogDataRequest(TypedDict, closed=True):
    display_name: NotRequired[
        "capo_ecr_public.types.registry_display_name.RegistryDisplayName"
    ]
    """<p>The display name for a public registry. The display name is shown as the repository author in the Amazon ECR Public Gallery.</p> <note> <p>The registry display name is only publicly visible in the Amazon ECR Public Gallery for verified accounts.</p> </note>"""
    description: NotRequired[
        "capo_ecr_public.types.registry_description.RegistryDescription"
    ]
    """<p>A description of the public registry. This description is shown in the Amazon ECR Public Gallery.</p>"""
    logo_image_blob: NotRequired["capo_ecr_public.types.logo_image_blob.LogoImageBlob"]
    """<p>The base64-encoded logo image for the public registry. This logo is shown in the Amazon ECR Public Gallery.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PutRegistryCatalogDataRequest) -> dict:
    out: dict = {}
    if "display_name" in value:
        out["displayName"] = value["display_name"]
    if "description" in value:
        out["description"] = value["description"]
    if "logo_image_blob" in value:
        import capo_ecr_public.types.logo_image_blob

        out["logoImageBlob"] = (
            capo_ecr_public.types.logo_image_blob._serialize_aws_json_1_1(
                value["logo_image_blob"]
            )
        )
    return out
