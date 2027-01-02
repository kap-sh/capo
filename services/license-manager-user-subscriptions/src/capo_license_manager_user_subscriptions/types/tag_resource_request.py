"""Generated from Smithy shape ``com.amazonaws.licensemanagerusersubscriptions#TagResourceRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_license_manager_user_subscriptions.types.resource_arn
    import capo_license_manager_user_subscriptions.types.tags


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: (
        "capo_license_manager_user_subscriptions.types.resource_arn.ResourceArn"
    )
    """<p>The Amazon Resource Name (ARN) of the resource that you want to tag.</p>"""
    tags: "capo_license_manager_user_subscriptions.types.tags.Tags"
    """<p>The tags to apply to the specified resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    import capo_license_manager_user_subscriptions.types.tags

    out["Tags"] = capo_license_manager_user_subscriptions.types.tags._serialize_json(
        value["tags"]
    )
    return out


def _redact_sensitive(value: TagResourceRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tags" in value:
        out["tags"] = "*** Sensitive Data Redacted ***"
    return out
