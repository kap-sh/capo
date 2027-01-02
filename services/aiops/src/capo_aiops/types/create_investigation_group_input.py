"""Generated from Smithy shape ``com.amazonaws.aiops#CreateInvestigationGroupInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_aiops.types.chatbot_notification_channel
    import capo_aiops.types.cross_account_configurations
    import capo_aiops.types.encryption_configuration
    import capo_aiops.types.retention
    import capo_aiops.types.role_arn
    import capo_aiops.types.string_with_pattern_and_length_limits
    import capo_aiops.types.tag_key_boundaries
    import capo_aiops.types.tags


class CreateInvestigationGroupInput(TypedDict, closed=True):
    name: "capo_aiops.types.string_with_pattern_and_length_limits.StringWithPatternAndLengthLimits"
    """<p>Provides a name for the investigation group.</p>"""
    role_arn: "capo_aiops.types.role_arn.RoleArn"
    """<p>Specify the ARN of the IAM role that CloudWatch investigations will use when it gathers investigation data. The permissions in this role determine which of your resources that CloudWatch investigations will have access to during investigations.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Investigations-Security.html#Investigations-Security-Data">How to control what data CloudWatch investigations has access to during investigations</a>.</p>"""
    encryption_configuration: NotRequired[
        "capo_aiops.types.encryption_configuration.EncryptionConfiguration"
    ]
    """<p>Use this structure if you want to use a customer managed KMS key to encrypt your investigation data. If you omit this parameter, CloudWatch investigations will use an Amazon Web Services key to encrypt the data. For more information, see <a href="https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Investigations-Security.html#Investigations-KMS">Encryption of investigation data</a>.</p>"""
    retention_in_days: NotRequired["capo_aiops.types.retention.Retention"]
    """<p>Specify how long that investigation data is kept. For more information, see <a href="https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Investigations-Retention.html">Operational investigation data retention</a>. </p> <p>If you omit this parameter, the default of 90 days is used.</p>"""
    tags: NotRequired["capo_aiops.types.tags.Tags"]
    """<p>A list of key-value pairs to associate with the investigation group. You can associate as many as 50 tags with an investigation group. To be able to associate tags when you create the investigation group, you must have the <code>cloudwatch:TagResource</code> permission.</p> <p>Tags can help you organize and categorize your resources. You can also use them to scope user permissions by granting a user permission to access or change only resources with certain tag values.</p>"""
    tag_key_boundaries: NotRequired[
        "capo_aiops.types.tag_key_boundaries.TagKeyBoundaries"
    ]
    """<p>Enter the existing custom tag keys for custom applications in your system. Resource tags help CloudWatch investigations narrow the search space when it is unable to discover definite relationships between resources. For example, to discover that an Amazon ECS service depends on an Amazon RDS database, CloudWatch investigations can discover this relationship using data sources such as X-Ray and CloudWatch Application Signals. However, if you haven't deployed these features, CloudWatch investigations will attempt to identify possible relationships. Tag boundaries can be used to narrow the resources that will be discovered by CloudWatch investigations in these cases.</p> <p>You don't need to enter tags created by myApplications or CloudFormation, because CloudWatch investigations can automatically detect those tags.</p>"""
    chatbot_notification_channel: NotRequired[
        "capo_aiops.types.chatbot_notification_channel.ChatbotNotificationChannel"
    ]
    """<p>Use this structure to integrate CloudWatch investigations with chat applications. This structure is a string array. For the first string, specify the ARN of an Amazon SNS topic. For the array of strings, specify the ARNs of one or more chat applications configurations that you want to associate with that topic. For more information about these configuration ARNs, see <a href="https://docs.aws.amazon.com/chatbot/latest/adminguide/getting-started.html">Getting started with Amazon Q in chat applications</a> and <a href="https://docs.aws.amazon.com/service-authorization/latest/reference/list_awschatbot.html#awschatbot-resources-for-iam-policies">Resource type defined by Amazon Web Services Chatbot</a>.</p>"""
    is_cloud_trail_event_history_enabled: NotRequired["bool"]
    """<p>Specify <code>true</code> to enable CloudWatch investigations to have access to change events that are recorded by CloudTrail. The default is <code>true</code>.</p>"""
    cross_account_configurations: NotRequired[
        "capo_aiops.types.cross_account_configurations.CrossAccountConfigurations"
    ]
    """<p>List of <code>sourceRoleArn</code> values that have been configured for cross-account access.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateInvestigationGroupInput) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    out["roleArn"] = value["role_arn"]
    if "encryption_configuration" in value:
        import capo_aiops.types.encryption_configuration

        out["encryptionConfiguration"] = (
            capo_aiops.types.encryption_configuration._serialize_json(
                value["encryption_configuration"]
            )
        )
    if "retention_in_days" in value:
        out["retentionInDays"] = value["retention_in_days"]
    if "tags" in value:
        import capo_aiops.types.tags

        out["tags"] = capo_aiops.types.tags._serialize_json(value["tags"])
    if "tag_key_boundaries" in value:
        import capo_aiops.types.tag_key_boundaries

        out["tagKeyBoundaries"] = capo_aiops.types.tag_key_boundaries._serialize_json(
            value["tag_key_boundaries"]
        )
    if "chatbot_notification_channel" in value:
        import capo_aiops.types.chatbot_notification_channel

        out["chatbotNotificationChannel"] = (
            capo_aiops.types.chatbot_notification_channel._serialize_json(
                value["chatbot_notification_channel"]
            )
        )
    if "is_cloud_trail_event_history_enabled" in value:
        out["isCloudTrailEventHistoryEnabled"] = value[
            "is_cloud_trail_event_history_enabled"
        ]
    if "cross_account_configurations" in value:
        import capo_aiops.types.cross_account_configurations

        out["crossAccountConfigurations"] = (
            capo_aiops.types.cross_account_configurations._serialize_json(
                value["cross_account_configurations"]
            )
        )
    return out
