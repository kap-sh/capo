"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#WebhookEventsSourceConfiguration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eventbridgev2.types.kms_key_identifier
    import capo_eventbridgev2.types.log_configuration
    import capo_eventbridgev2.types.role_arn
    import capo_eventbridgev2.types.webhook_auth_configuration
    import capo_eventbridgev2.types.webhook_deduplication_configuration
    import capo_eventbridgev2.types.webhook_metadata_http_header_list


class WebhookEventsSourceConfiguration(TypedDict, closed=True):
    auth_configuration: (
        "capo_eventbridgev2.types.webhook_auth_configuration.WebhookAuthConfiguration"
    )
    """<p>How the provider authenticates its requests. Exactly one authentication type must be set, and it can't be changed after the EventSource is created.</p>"""
    kms_key_identifier: NotRequired[
        "capo_eventbridgev2.types.kms_key_identifier.KmsKeyIdentifier"
    ]
    """<p>Optional. The AWS KMS key that encrypts the EventSource's secret in AWS Secrets Manager. Omit it to encrypt the secret with the AWS managed key aws/secretsmanager. A key you supply must be an enabled customer managed key in your account and Region. Changing it re-encrypts the secret under the new key. The previous key can still decrypt the stored versions until the credential is next rotated.</p>"""
    role_arn: "capo_eventbridgev2.types.role_arn.RoleArn"
    """<p>IAM role the service assumes to put the webhook's events on the event bus. Must belong to the calling account.</p>"""
    metadata_http_headers: NotRequired[
        "capo_eventbridgev2.types.webhook_metadata_http_header_list.WebhookMetadataHttpHeaderList"
    ]
    """<p>The HTTP request headers to add to each event's metadata, up to 20. Header names are case-insensitive and can't repeat. Each header is added under its lowercase name. Omit the list to add no headers. Headers that carry credentials or that describe the network path, and the header that carries the static token, can't be listed.</p>"""
    deduplication_configuration: NotRequired[
        "capo_eventbridgev2.types.webhook_deduplication_configuration.WebhookDeduplicationConfiguration"
    ]
    """<p>Optional. Deduplicates this EventSource's events on the event bus. Omit it to deduplicate nothing.</p>"""
    log_configuration: NotRequired[
        "capo_eventbridgev2.types.log_configuration.LogConfiguration"
    ]
    """<p>Optional. Controls the log records EventBridge delivers for this EventSource's webhook requests. Omit it to deliver no logs. Logs are delivered to the destinations you configure with Amazon CloudWatch Logs vended log delivery.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: WebhookEventsSourceConfiguration) -> dict:
    out: dict = {}
    import capo_eventbridgev2.types.webhook_auth_configuration

    out["AuthConfiguration"] = (
        capo_eventbridgev2.types.webhook_auth_configuration._serialize_cbor(
            value["auth_configuration"]
        )
    )
    if "kms_key_identifier" in value:
        out["KmsKeyIdentifier"] = value["kms_key_identifier"]
    out["RoleArn"] = value["role_arn"]
    if "metadata_http_headers" in value:
        import capo_eventbridgev2.types.webhook_metadata_http_header_list

        out["MetadataHttpHeaders"] = (
            capo_eventbridgev2.types.webhook_metadata_http_header_list._serialize_cbor(
                value["metadata_http_headers"]
            )
        )
    if "deduplication_configuration" in value:
        import capo_eventbridgev2.types.webhook_deduplication_configuration

        out["DeduplicationConfiguration"] = (
            capo_eventbridgev2.types.webhook_deduplication_configuration._serialize_cbor(
                value["deduplication_configuration"]
            )
        )
    if "log_configuration" in value:
        import capo_eventbridgev2.types.log_configuration

        out["LogConfiguration"] = (
            capo_eventbridgev2.types.log_configuration._serialize_cbor(
                value["log_configuration"]
            )
        )
    return out


def _deserialize_cbor(data: dict) -> WebhookEventsSourceConfiguration:
    out: WebhookEventsSourceConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("AuthConfiguration") is not None:
        import capo_eventbridgev2.types.webhook_auth_configuration

        out["auth_configuration"] = (
            capo_eventbridgev2.types.webhook_auth_configuration._deserialize_cbor(
                data["AuthConfiguration"]
            )
        )
    else:
        out["auth_configuration"] = {"$unknown": {"name": ""}}
    if data.get("KmsKeyIdentifier") is not None:
        out["kms_key_identifier"] = data["KmsKeyIdentifier"]
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    else:
        out["role_arn"] = ""
    if data.get("MetadataHttpHeaders") is not None:
        import capo_eventbridgev2.types.webhook_metadata_http_header_list

        out["metadata_http_headers"] = (
            capo_eventbridgev2.types.webhook_metadata_http_header_list._deserialize_cbor(
                data["MetadataHttpHeaders"]
            )
        )
    if data.get("DeduplicationConfiguration") is not None:
        import capo_eventbridgev2.types.webhook_deduplication_configuration

        out["deduplication_configuration"] = (
            capo_eventbridgev2.types.webhook_deduplication_configuration._deserialize_cbor(
                data["DeduplicationConfiguration"]
            )
        )
    if data.get("LogConfiguration") is not None:
        import capo_eventbridgev2.types.log_configuration

        out["log_configuration"] = (
            capo_eventbridgev2.types.log_configuration._deserialize_cbor(
                data["LogConfiguration"]
            )
        )
    return out


def _redact_sensitive(value: WebhookEventsSourceConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "auth_configuration" in value:
        import capo_eventbridgev2.types.webhook_auth_configuration

        out["auth_configuration"] = (
            capo_eventbridgev2.types.webhook_auth_configuration._redact_sensitive(
                value["auth_configuration"]
            )
        )
    return out
