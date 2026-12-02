"""Generated from Smithy shape ``com.amazonaws.networkmanager#CreateSseConnectRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.boolean
    import capo_networkmanager.types.client_token
    import capo_networkmanager.types.constrained_string
    import capo_networkmanager.types.sse_license_model
    import capo_networkmanager.types.sse_region_name_list
    import capo_networkmanager.types.sse_vendor
    import capo_networkmanager.types.tag_list


class CreateSseConnectRequest(TypedDict, closed=True):
    description: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>A description of the SSE connect.</p>"""
    sse_regions: "capo_networkmanager.types.sse_region_name_list.SseRegionNameList"
    """<p>The Regions where the SSE connect peers with the SSE provider. You must specify at least two Regions, and the SSE provider must be available in each Region.</p>"""
    sse_vendor: "capo_networkmanager.types.sse_vendor.SseVendor"
    """<p>The SSE provider to connect to. You can't change the SSE provider after you create the SSE connect.</p>"""
    sse_license_model: NotRequired[
        "capo_networkmanager.types.sse_license_model.SseLicenseModel"
    ]
    """<p>How you subscribe to the SSE provider. Valid values:</p> <ul> <li> <p> <code>BRING_YOUR_OWN_LICENSE</code> – You have an agreement directly with the SSE provider. This is the default.</p> </li> <li> <p> <code>AWS_MARKETPLACE</code> – You subscribed to the SSE provider through Amazon Web Services Marketplace.</p> </li> </ul>"""
    dry_run: NotRequired["capo_networkmanager.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>AccessDeniedException</code>.</p>"""
    tags: NotRequired["capo_networkmanager.types.tag_list.TagList"]
    """<p>The tags to apply to the SSE connect.</p>"""
    client_token: NotRequired["capo_networkmanager.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token, the operation returns the result of the original request instead of creating another resource.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateSseConnectRequest) -> dict:
    out: dict = {}
    if "description" in value:
        out["Description"] = value["description"]
    import capo_networkmanager.types.sse_region_name_list

    out["SseRegions"] = capo_networkmanager.types.sse_region_name_list.serialize_json(
        value["sse_regions"]
    )
    out["SseVendor"] = value["sse_vendor"]
    if "sse_license_model" in value:
        import capo_networkmanager.types.sse_license_model

        out["SseLicenseModel"] = (
            capo_networkmanager.types.sse_license_model.serialize_json(
                value["sse_license_model"]
            )
        )
    if "dry_run" in value:
        out["DryRun"] = value["dry_run"]
    if "tags" in value:
        import capo_networkmanager.types.tag_list

        out["Tags"] = capo_networkmanager.types.tag_list.serialize_json(value["tags"])
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    return out


def deserialize_json(data: dict) -> CreateSseConnectRequest:
    out: CreateSseConnectRequest = {}  # type: ignore[typeddict-item]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("SseRegions") is not None:
        import capo_networkmanager.types.sse_region_name_list

        out["sse_regions"] = (
            capo_networkmanager.types.sse_region_name_list.deserialize_json(
                data["SseRegions"]
            )
        )
    else:
        out["sse_regions"] = []
    if data.get("SseVendor") is not None:
        out["sse_vendor"] = data["SseVendor"]
    else:
        out["sse_vendor"] = ""
    if data.get("SseLicenseModel") is not None:
        import capo_networkmanager.types.sse_license_model

        out["sse_license_model"] = (
            capo_networkmanager.types.sse_license_model.deserialize_json(
                data["SseLicenseModel"]
            )
        )
    if data.get("DryRun") is not None:
        out["dry_run"] = data["DryRun"]
    if data.get("Tags") is not None:
        import capo_networkmanager.types.tag_list

        out["tags"] = capo_networkmanager.types.tag_list.deserialize_json(data["Tags"])
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    return out
