"""Generated from Smithy shape ``com.amazonaws.connect#CreateViewVersionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.view_content_sha256
    import capo_connect.types.view_description
    import capo_connect.types.view_id
    import capo_connect.types.views_instance_id


class CreateViewVersionRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.views_instance_id.ViewsInstanceId"
    """<p>The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the instance.</p>"""
    view_id: "capo_connect.types.view_id.ViewId"
    """<p>The identifier of the view. Both <code>ViewArn</code> and <code>ViewId</code> can be used.</p>"""
    version_description: NotRequired[
        "capo_connect.types.view_description.ViewDescription"
    ]
    """<p>The description for the version being published.</p>"""
    view_content_sha256: NotRequired[
        "capo_connect.types.view_content_sha256.ViewContentSha256"
    ]
    """<p>Indicates the checksum value of the latest published view content.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateViewVersionRequest) -> dict:
    out: dict = {}
    if "version_description" in value:
        out["VersionDescription"] = value["version_description"]
    if "view_content_sha256" in value:
        out["ViewContentSha256"] = value["view_content_sha256"]
    return out
