"""Generated from Smithy shape ``com.amazonaws.ec2#ImportImageLicenseConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.string


class ImportImageLicenseConfigurationRequest(TypedDict, closed=True):
    license_configuration_arn: NotRequired["capo_ec2.types.string.String"]
    """<p>The ARN of a license configuration.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ImportImageLicenseConfigurationRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "license_configuration_arn" in value:
        pairs.append(
            (
                f"{key_prefix}LicenseConfigurationArn",
                str(value["license_configuration_arn"]),
            )
        )
