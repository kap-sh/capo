"""Generated from Smithy shape ``com.amazonaws.sesv2#CreateTenantRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.tag_list
    import capo_sesv2.types.tenant_name
    import capo_sesv2.types.tenant_suppression_attributes


class CreateTenantRequest(TypedDict, closed=True):
    tenant_name: "capo_sesv2.types.tenant_name.TenantName"
    """<p>The name of the tenant to create. The name can contain up to 64 alphanumeric characters, including letters, numbers, hyphens (-) and underscores (_) only.</p>"""
    tags: NotRequired["capo_sesv2.types.tag_list.TagList"]
    """<p>An array of objects that define the tags (keys and values) to associate with the tenant</p>"""
    suppression_attributes: NotRequired[
        "capo_sesv2.types.tenant_suppression_attributes.TenantSuppressionAttributes"
    ]
    """<p>An object that contains information about the suppression list preferences for the tenant. Use this to configure tenant-level suppression at creation time.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateTenantRequest) -> dict:
    out: dict = {}
    out["TenantName"] = value["tenant_name"]
    if "tags" in value:
        import capo_sesv2.types.tag_list

        out["Tags"] = capo_sesv2.types.tag_list._serialize_json(value["tags"])
    if "suppression_attributes" in value:
        import capo_sesv2.types.tenant_suppression_attributes

        out["SuppressionAttributes"] = (
            capo_sesv2.types.tenant_suppression_attributes._serialize_json(
                value["suppression_attributes"]
            )
        )
    return out
