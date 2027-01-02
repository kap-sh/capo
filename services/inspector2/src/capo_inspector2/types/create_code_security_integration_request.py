"""Generated from Smithy shape ``com.amazonaws.inspector2#CreateCodeSecurityIntegrationRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.create_integration_detail
    import capo_inspector2.types.integration_name
    import capo_inspector2.types.integration_type
    import capo_inspector2.types.tag_map


class CreateCodeSecurityIntegrationRequest(TypedDict, closed=True):
    name: "capo_inspector2.types.integration_name.IntegrationName"
    """<p>The name of the code security integration.</p>"""
    type: "capo_inspector2.types.integration_type.IntegrationType"
    """<p>The type of repository provider for the integration.</p>"""
    details: NotRequired[
        "capo_inspector2.types.create_integration_detail.CreateIntegrationDetail"
    ]
    """<p>The integration details specific to the repository provider type.</p>"""
    tags: NotRequired["capo_inspector2.types.tag_map.TagMap"]
    """<p>The tags to apply to the code security integration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateCodeSecurityIntegrationRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    import capo_inspector2.types.integration_type

    out["type"] = capo_inspector2.types.integration_type._serialize_json(value["type"])
    if "details" in value:
        import capo_inspector2.types.create_integration_detail

        out["details"] = (
            capo_inspector2.types.create_integration_detail._serialize_json(
                value["details"]
            )
        )
    if "tags" in value:
        import capo_inspector2.types.tag_map

        out["tags"] = capo_inspector2.types.tag_map._serialize_json(value["tags"])
    return out


def _redact_sensitive(value: CreateCodeSecurityIntegrationRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "details" in value:
        import capo_inspector2.types.create_integration_detail

        out["details"] = (
            capo_inspector2.types.create_integration_detail._redact_sensitive(
                value["details"]
            )
        )
    return out
