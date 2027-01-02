"""Generated from Smithy shape ``com.amazonaws.ec2#ImportImageLicenseConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string


class ImportImageLicenseConfigurationResponse(TypedDict, closed=True):
    license_configuration_arn: NotRequired["capo_ec2.types.string.String"]
    """<p>The ARN of a license configuration.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ImportImageLicenseConfigurationResponse:
    out: ImportImageLicenseConfigurationResponse = {}  # type: ignore[typeddict-item]
    child_license_configuration_arn = el.find("licenseConfigurationArn")
    if child_license_configuration_arn is not None:
        out["license_configuration_arn"] = str(
            child_license_configuration_arn.text or ""
        )
    return out
