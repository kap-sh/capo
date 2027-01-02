"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsElasticsearchDomainLogPublishingOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.aws_elasticsearch_domain_log_publishing_options_log_config


class AwsElasticsearchDomainLogPublishingOptions(TypedDict, closed=True):
    index_slow_logs: NotRequired[
        "capo_securityhub.types.aws_elasticsearch_domain_log_publishing_options_log_config.AwsElasticsearchDomainLogPublishingOptionsLogConfig"
    ]
    """<p>Configures the OpenSearch index logs publishing.</p>"""
    search_slow_logs: NotRequired[
        "capo_securityhub.types.aws_elasticsearch_domain_log_publishing_options_log_config.AwsElasticsearchDomainLogPublishingOptionsLogConfig"
    ]
    """<p>Configures the OpenSearch search slow log publishing.</p>"""
    audit_logs: NotRequired[
        "capo_securityhub.types.aws_elasticsearch_domain_log_publishing_options_log_config.AwsElasticsearchDomainLogPublishingOptionsLogConfig"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsElasticsearchDomainLogPublishingOptions) -> dict:
    out: dict = {}
    if "index_slow_logs" in value:
        import capo_securityhub.types.aws_elasticsearch_domain_log_publishing_options_log_config

        out["IndexSlowLogs"] = (
            capo_securityhub.types.aws_elasticsearch_domain_log_publishing_options_log_config._serialize_json(
                value["index_slow_logs"]
            )
        )
    if "search_slow_logs" in value:
        import capo_securityhub.types.aws_elasticsearch_domain_log_publishing_options_log_config

        out["SearchSlowLogs"] = (
            capo_securityhub.types.aws_elasticsearch_domain_log_publishing_options_log_config._serialize_json(
                value["search_slow_logs"]
            )
        )
    if "audit_logs" in value:
        import capo_securityhub.types.aws_elasticsearch_domain_log_publishing_options_log_config

        out["AuditLogs"] = (
            capo_securityhub.types.aws_elasticsearch_domain_log_publishing_options_log_config._serialize_json(
                value["audit_logs"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AwsElasticsearchDomainLogPublishingOptions:
    out: AwsElasticsearchDomainLogPublishingOptions = {}  # type: ignore[typeddict-item]
    if data.get("IndexSlowLogs") is not None:
        import capo_securityhub.types.aws_elasticsearch_domain_log_publishing_options_log_config

        out["index_slow_logs"] = (
            capo_securityhub.types.aws_elasticsearch_domain_log_publishing_options_log_config._deserialize_json(
                data["IndexSlowLogs"]
            )
        )
    if data.get("SearchSlowLogs") is not None:
        import capo_securityhub.types.aws_elasticsearch_domain_log_publishing_options_log_config

        out["search_slow_logs"] = (
            capo_securityhub.types.aws_elasticsearch_domain_log_publishing_options_log_config._deserialize_json(
                data["SearchSlowLogs"]
            )
        )
    if data.get("AuditLogs") is not None:
        import capo_securityhub.types.aws_elasticsearch_domain_log_publishing_options_log_config

        out["audit_logs"] = (
            capo_securityhub.types.aws_elasticsearch_domain_log_publishing_options_log_config._deserialize_json(
                data["AuditLogs"]
            )
        )
    return out
