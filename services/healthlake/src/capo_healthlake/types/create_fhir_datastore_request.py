"""Generated from Smithy shape ``com.amazonaws.healthlake#CreateFHIRDatastoreRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_healthlake.types.analytics_configuration
    import capo_healthlake.types.backup_configuration
    import capo_healthlake.types.client_token_string
    import capo_healthlake.types.datastore_name
    import capo_healthlake.types.fhir_version
    import capo_healthlake.types.identity_provider_configuration
    import capo_healthlake.types.nlp_configuration
    import capo_healthlake.types.preload_data_config
    import capo_healthlake.types.profile_configuration
    import capo_healthlake.types.sse_configuration
    import capo_healthlake.types.tag_list


class CreateFHIRDatastoreRequest(TypedDict, closed=True):
    datastore_name: NotRequired["capo_healthlake.types.datastore_name.DatastoreName"]
    """<p>The data store name (user-generated).</p>"""
    datastore_type_version: "capo_healthlake.types.fhir_version.FHIRVersion"
    """<p>The FHIR release version supported by the data store. Current support is for version <code>R4</code>.</p>"""
    sse_configuration: NotRequired[
        "capo_healthlake.types.sse_configuration.SseConfiguration"
    ]
    """<p>The server-side encryption key configuration for a customer-provided encryption key specified for creating a data store. </p>"""
    preload_data_config: NotRequired[
        "capo_healthlake.types.preload_data_config.PreloadDataConfig"
    ]
    """<p>An optional parameter to preload (import) open source Synthea FHIR data upon creation of the data store.</p>"""
    client_token: NotRequired[
        "capo_healthlake.types.client_token_string.ClientTokenString"
    ]
    """<p>An optional user-provided token to ensure API idempotency.</p>"""
    tags: NotRequired["capo_healthlake.types.tag_list.TagList"]
    """<p>The resource tags applied to a data store when it is created.</p>"""
    identity_provider_configuration: NotRequired[
        "capo_healthlake.types.identity_provider_configuration.IdentityProviderConfiguration"
    ]
    """<p>The identity provider configuration to use for the data store.</p>"""
    analytics_configuration: NotRequired[
        "capo_healthlake.types.analytics_configuration.AnalyticsConfiguration"
    ]
    """<p>The analytics configuration for the data store.</p>"""
    nlp_configuration: NotRequired[
        "capo_healthlake.types.nlp_configuration.NlpConfiguration"
    ]
    """<p>The natural language processing (NLP) configuration for the data store.</p>"""
    profile_configuration: NotRequired[
        "capo_healthlake.types.profile_configuration.ProfileConfiguration"
    ]
    """<p>The profile configuration for the data store.</p>"""
    backup_configuration: NotRequired[
        "capo_healthlake.types.backup_configuration.BackupConfiguration"
    ]
    """The backup configuration for the data store. Backup is in preview and is available only to allowlisted accounts."""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CreateFHIRDatastoreRequest) -> dict:
    out: dict = {}
    if "datastore_name" in value:
        out["DatastoreName"] = value["datastore_name"]
    import capo_healthlake.types.fhir_version

    out["DatastoreTypeVersion"] = (
        capo_healthlake.types.fhir_version._serialize_aws_json_1_0(
            value["datastore_type_version"]
        )
    )
    if "sse_configuration" in value:
        import capo_healthlake.types.sse_configuration

        out["SseConfiguration"] = (
            capo_healthlake.types.sse_configuration._serialize_aws_json_1_0(
                value["sse_configuration"]
            )
        )
    if "preload_data_config" in value:
        import capo_healthlake.types.preload_data_config

        out["PreloadDataConfig"] = (
            capo_healthlake.types.preload_data_config._serialize_aws_json_1_0(
                value["preload_data_config"]
            )
        )
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    if "tags" in value:
        import capo_healthlake.types.tag_list

        out["Tags"] = capo_healthlake.types.tag_list._serialize_aws_json_1_0(
            value["tags"]
        )
    if "identity_provider_configuration" in value:
        import capo_healthlake.types.identity_provider_configuration

        out["IdentityProviderConfiguration"] = (
            capo_healthlake.types.identity_provider_configuration._serialize_aws_json_1_0(
                value["identity_provider_configuration"]
            )
        )
    if "analytics_configuration" in value:
        import capo_healthlake.types.analytics_configuration

        out["AnalyticsConfiguration"] = (
            capo_healthlake.types.analytics_configuration._serialize_aws_json_1_0(
                value["analytics_configuration"]
            )
        )
    if "nlp_configuration" in value:
        import capo_healthlake.types.nlp_configuration

        out["NlpConfiguration"] = (
            capo_healthlake.types.nlp_configuration._serialize_aws_json_1_0(
                value["nlp_configuration"]
            )
        )
    if "profile_configuration" in value:
        import capo_healthlake.types.profile_configuration

        out["ProfileConfiguration"] = (
            capo_healthlake.types.profile_configuration._serialize_aws_json_1_0(
                value["profile_configuration"]
            )
        )
    if "backup_configuration" in value:
        import capo_healthlake.types.backup_configuration

        out["BackupConfiguration"] = (
            capo_healthlake.types.backup_configuration._serialize_aws_json_1_0(
                value["backup_configuration"]
            )
        )
    return out
