"""Generated from Smithy shape ``com.amazonaws.wickr#CreateNetworkRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.access_level
    import capo_wickr.types.client_token
    import capo_wickr.types.generic_string
    import capo_wickr.types.network_tags


class CreateNetworkRequest(TypedDict, closed=True):
    network_name: "capo_wickr.types.generic_string.GenericString"
    """<p>The name for the new network. Must be between 1 and 20 characters.</p>"""
    access_level: "capo_wickr.types.access_level.AccessLevel"
    """<p>The access level for the network. Valid values are STANDARD or PREMIUM, which determine the features and capabilities available to network members.</p>"""
    enable_premium_free_trial: NotRequired["bool"]
    """<p>Specifies whether to enable a premium free trial for the network. It is optional and has a default value as false. When set to true, the network starts with premium features for a limited trial period. </p>"""
    client_token: NotRequired["capo_wickr.types.client_token.ClientToken"]
    """A unique token used to make CreateNetwork idempotent. Requests using the same token and identical parameters return the original result for eight hours; reusing the token with different parameters returns a validation error."""
    encryption_key_arn: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>The ARN of the Amazon Web Services KMS customer managed key to use for encrypting sensitive data in the network.</p>"""
    tags: NotRequired["capo_wickr.types.network_tags.NetworkTags"]
    """<p>The tag key-value pairs to apply to the network when it is created. If you don't specify tags, the network is created without any.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateNetworkRequest) -> dict:
    out: dict = {}
    out["networkName"] = value["network_name"]
    import capo_wickr.types.access_level

    out["accessLevel"] = capo_wickr.types.access_level._serialize_json(
        value["access_level"]
    )
    if "enable_premium_free_trial" in value:
        out["enablePremiumFreeTrial"] = value["enable_premium_free_trial"]
    if "encryption_key_arn" in value:
        out["encryptionKeyArn"] = value["encryption_key_arn"]
    if "tags" in value:
        import capo_wickr.types.network_tags

        out["tags"] = capo_wickr.types.network_tags._serialize_json(value["tags"])
    return out


def _redact_sensitive(value: CreateNetworkRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "client_token" in value:
        out["client_token"] = "*** Sensitive Data Redacted ***"
    return out
