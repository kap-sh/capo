"""Generated from Smithy shape ``com.amazonaws.ec2#ImportImageLicenseSpecificationListRequest``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.import_image_license_configuration_request

ImportImageLicenseSpecificationListRequest: TypeAlias = list[
    "capo_ec2.types.import_image_license_configuration_request.ImportImageLicenseConfigurationRequest"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ImportImageLicenseSpecificationListRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.import_image_license_configuration_request

        capo_ec2.types.import_image_license_configuration_request._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
