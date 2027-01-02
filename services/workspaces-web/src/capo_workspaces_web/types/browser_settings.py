"""Generated from Smithy shape ``com.amazonaws.workspacesweb#BrowserSettings``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces_web.types.arn
    import capo_workspaces_web.types.arn_list
    import capo_workspaces_web.types.browser_policy
    import capo_workspaces_web.types.encryption_context_map
    import capo_workspaces_web.types.key_arn
    import capo_workspaces_web.types.web_content_filtering_policy


class BrowserSettings(TypedDict, closed=True):
    browser_settings_arn: "capo_workspaces_web.types.arn.ARN"
    """<p>The ARN of the browser settings.</p>"""
    associated_portal_arns: NotRequired["capo_workspaces_web.types.arn_list.ArnList"]
    """<p>A list of web portal ARNs that this browser settings is associated with.</p>"""
    browser_policy: NotRequired[
        "capo_workspaces_web.types.browser_policy.BrowserPolicy"
    ]
    """<p>A JSON string containing Chrome Enterprise policies that will be applied to all streaming sessions.</p>"""
    customer_managed_key: NotRequired["capo_workspaces_web.types.key_arn.keyArn"]
    """<p>The customer managed key used to encrypt sensitive information in the browser settings.</p>"""
    additional_encryption_context: NotRequired[
        "capo_workspaces_web.types.encryption_context_map.EncryptionContextMap"
    ]
    """<p>The additional encryption context of the browser settings.</p>"""
    web_content_filtering_policy: NotRequired[
        "capo_workspaces_web.types.web_content_filtering_policy.WebContentFilteringPolicy"
    ]
    """<p>The policy that specifies which URLs end users are allowed to access or which URLs or domain categories they are restricted from accessing for enhanced security.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BrowserSettings:
    out: BrowserSettings = {}  # type: ignore[typeddict-item]
    if data.get("browserSettingsArn") is not None:
        out["browser_settings_arn"] = data["browserSettingsArn"]
    else:
        out["browser_settings_arn"] = ""
    if data.get("associatedPortalArns") is not None:
        import capo_workspaces_web.types.arn_list

        out["associated_portal_arns"] = (
            capo_workspaces_web.types.arn_list._deserialize_json(
                data["associatedPortalArns"]
            )
        )
    if data.get("browserPolicy") is not None:
        out["browser_policy"] = data["browserPolicy"]
    if data.get("customerManagedKey") is not None:
        out["customer_managed_key"] = data["customerManagedKey"]
    if data.get("additionalEncryptionContext") is not None:
        import capo_workspaces_web.types.encryption_context_map

        out["additional_encryption_context"] = (
            capo_workspaces_web.types.encryption_context_map._deserialize_json(
                data["additionalEncryptionContext"]
            )
        )
    if data.get("webContentFilteringPolicy") is not None:
        import capo_workspaces_web.types.web_content_filtering_policy

        out["web_content_filtering_policy"] = (
            capo_workspaces_web.types.web_content_filtering_policy._deserialize_json(
                data["webContentFilteringPolicy"]
            )
        )
    return out


def _redact_sensitive(value: BrowserSettings) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "browser_policy" in value:
        out["browser_policy"] = "*** Sensitive Data Redacted ***"
    if "web_content_filtering_policy" in value:
        import capo_workspaces_web.types.web_content_filtering_policy

        out["web_content_filtering_policy"] = (
            capo_workspaces_web.types.web_content_filtering_policy._redact_sensitive(
                value["web_content_filtering_policy"]
            )
        )
    return out
