"""Generated from Smithy shape ``com.amazonaws.licensemanager#OrganizationConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.boolean


class OrganizationConfiguration(TypedDict, closed=True):
    enable_integration: "capo_license_manager.types.boolean.Boolean"
    """<p>Enables Organizations integration.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OrganizationConfiguration) -> dict:
    out: dict = {}
    out["EnableIntegration"] = value.get("enable_integration", False)
    return out


def _deserialize_aws_json_1_1(data: dict) -> OrganizationConfiguration:
    out: OrganizationConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("EnableIntegration") is not None:
        out["enable_integration"] = data["EnableIntegration"]
    else:
        out["enable_integration"] = False
    return out
