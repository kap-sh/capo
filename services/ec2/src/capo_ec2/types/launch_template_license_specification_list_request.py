"""Generated from Smithy shape ``com.amazonaws.ec2#LaunchTemplateLicenseSpecificationListRequest``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.launch_template_license_configuration_request

LaunchTemplateLicenseSpecificationListRequest: TypeAlias = list[
    "capo_ec2.types.launch_template_license_configuration_request.LaunchTemplateLicenseConfigurationRequest"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: LaunchTemplateLicenseSpecificationListRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.launch_template_license_configuration_request

        capo_ec2.types.launch_template_license_configuration_request._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
