"""Generated from Smithy shape ``com.amazonaws.opensearch#AdvancedSecurityOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.boolean
    import capo_opensearch.types.disable_timestamp
    import capo_opensearch.types.iam_federation_options_output
    import capo_opensearch.types.jwt_options_output
    import capo_opensearch.types.saml_options_output


class AdvancedSecurityOptions(TypedDict, closed=True):
    enabled: NotRequired["capo_opensearch.types.boolean.Boolean"]
    """<p>True if fine-grained access control is enabled.</p>"""
    internal_user_database_enabled: NotRequired["capo_opensearch.types.boolean.Boolean"]
    """<p>True if the internal user database is enabled.</p>"""
    saml_options: NotRequired[
        "capo_opensearch.types.saml_options_output.SAMLOptionsOutput"
    ]
    """<p>Container for information about the SAML configuration for OpenSearch Dashboards.</p>"""
    jwt_options: NotRequired[
        "capo_opensearch.types.jwt_options_output.JWTOptionsOutput"
    ]
    """<p>Container for information about the JWT configuration of the Amazon OpenSearch Service.</p>"""
    iam_federation_options: NotRequired[
        "capo_opensearch.types.iam_federation_options_output.IAMFederationOptionsOutput"
    ]
    """<p>Configuration options for IAM identity federation in advanced security settings.</p>"""
    anonymous_auth_disable_date: NotRequired[
        "capo_opensearch.types.disable_timestamp.DisableTimestamp"
    ]
    """<p>Date and time when the migration period will be disabled. Only necessary when <a href="https://docs.aws.amazon.com/opensearch-service/latest/developerguide/fgac.html#fgac-enabling-existing">enabling fine-grained access control on an existing domain</a>.</p>"""
    anonymous_auth_enabled: NotRequired["capo_opensearch.types.boolean.Boolean"]
    """<p>True if a 30-day migration period is enabled, during which administrators can create role mappings. Only necessary when <a href="https://docs.aws.amazon.com/opensearch-service/latest/developerguide/fgac.html#fgac-enabling-existing">enabling fine-grained access control on an existing domain</a>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AdvancedSecurityOptions:
    out: AdvancedSecurityOptions = {}  # type: ignore[typeddict-item]
    if data.get("Enabled") is not None:
        out["enabled"] = data["Enabled"]
    if data.get("InternalUserDatabaseEnabled") is not None:
        out["internal_user_database_enabled"] = data["InternalUserDatabaseEnabled"]
    if data.get("SAMLOptions") is not None:
        import capo_opensearch.types.saml_options_output

        out["saml_options"] = (
            capo_opensearch.types.saml_options_output._deserialize_json(
                data["SAMLOptions"]
            )
        )
    if data.get("JWTOptions") is not None:
        import capo_opensearch.types.jwt_options_output

        out["jwt_options"] = capo_opensearch.types.jwt_options_output._deserialize_json(
            data["JWTOptions"]
        )
    if data.get("IAMFederationOptions") is not None:
        import capo_opensearch.types.iam_federation_options_output

        out["iam_federation_options"] = (
            capo_opensearch.types.iam_federation_options_output._deserialize_json(
                data["IAMFederationOptions"]
            )
        )
    if data.get("AnonymousAuthDisableDate") is not None:
        import capo_opensearch.types.disable_timestamp

        out["anonymous_auth_disable_date"] = (
            capo_opensearch.types.disable_timestamp._deserialize_json(
                data["AnonymousAuthDisableDate"]
            )
        )
    if data.get("AnonymousAuthEnabled") is not None:
        out["anonymous_auth_enabled"] = data["AnonymousAuthEnabled"]
    return out
