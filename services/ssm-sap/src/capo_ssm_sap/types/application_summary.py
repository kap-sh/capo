"""Generated from Smithy shape ``com.amazonaws.ssmsap#ApplicationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_sap.types.application_discovery_status
    import capo_ssm_sap.types.application_id
    import capo_ssm_sap.types.application_type
    import capo_ssm_sap.types.ssm_sap_arn
    import capo_ssm_sap.types.tag_map


class ApplicationSummary(TypedDict, closed=True):
    id: NotRequired["capo_ssm_sap.types.application_id.ApplicationId"]
    """<p>The ID of the application.</p>"""
    discovery_status: NotRequired[
        "capo_ssm_sap.types.application_discovery_status.ApplicationDiscoveryStatus"
    ]
    """<p>The status of the latest discovery.</p>"""
    type: NotRequired["capo_ssm_sap.types.application_type.ApplicationType"]
    """<p>The type of the application.</p>"""
    arn: NotRequired["capo_ssm_sap.types.ssm_sap_arn.SsmSapArn"]
    """<p>The Amazon Resource Name (ARN) of the application.</p>"""
    tags: NotRequired["capo_ssm_sap.types.tag_map.TagMap"]
    """<p>The tags on the application.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ApplicationSummary:
    out: ApplicationSummary = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("DiscoveryStatus") is not None:
        import capo_ssm_sap.types.application_discovery_status

        out["discovery_status"] = (
            capo_ssm_sap.types.application_discovery_status._deserialize_json(
                data["DiscoveryStatus"]
            )
        )
    if data.get("Type") is not None:
        import capo_ssm_sap.types.application_type

        out["type"] = capo_ssm_sap.types.application_type._deserialize_json(
            data["Type"]
        )
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Tags") is not None:
        import capo_ssm_sap.types.tag_map

        out["tags"] = capo_ssm_sap.types.tag_map._deserialize_json(data["Tags"])
    return out
