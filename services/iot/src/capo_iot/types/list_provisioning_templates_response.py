"""Generated from Smithy shape ``com.amazonaws.iot#ListProvisioningTemplatesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.next_token
    import capo_iot.types.provisioning_template_listing


class ListProvisioningTemplatesResponse(TypedDict, closed=True):
    templates: NotRequired[
        "capo_iot.types.provisioning_template_listing.ProvisioningTemplateListing"
    ]
    """<p>A list of provisioning templates</p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p>A token to retrieve the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListProvisioningTemplatesResponse:
    out: ListProvisioningTemplatesResponse = {}  # type: ignore[typeddict-item]
    if data.get("templates") is not None:
        import capo_iot.types.provisioning_template_listing

        out["templates"] = (
            capo_iot.types.provisioning_template_listing._deserialize_json(
                data["templates"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
