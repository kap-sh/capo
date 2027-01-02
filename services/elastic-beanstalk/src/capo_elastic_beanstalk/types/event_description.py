"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#EventDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.application_name
    import capo_elastic_beanstalk.types.configuration_template_name
    import capo_elastic_beanstalk.types.environment_name
    import capo_elastic_beanstalk.types.event_date
    import capo_elastic_beanstalk.types.event_message
    import capo_elastic_beanstalk.types.event_severity
    import capo_elastic_beanstalk.types.platform_arn
    import capo_elastic_beanstalk.types.request_id
    import capo_elastic_beanstalk.types.version_label


class EventDescription(TypedDict, closed=True):
    event_date: NotRequired["capo_elastic_beanstalk.types.event_date.EventDate"]
    """<p>The date when the event occurred.</p>"""
    message: NotRequired["capo_elastic_beanstalk.types.event_message.EventMessage"]
    """<p>The event message.</p>"""
    application_name: NotRequired[
        "capo_elastic_beanstalk.types.application_name.ApplicationName"
    ]
    """<p>The application associated with the event.</p>"""
    version_label: NotRequired[
        "capo_elastic_beanstalk.types.version_label.VersionLabel"
    ]
    """<p>The release label for the application version associated with this event.</p>"""
    template_name: NotRequired[
        "capo_elastic_beanstalk.types.configuration_template_name.ConfigurationTemplateName"
    ]
    """<p>The name of the configuration associated with this event.</p>"""
    environment_name: NotRequired[
        "capo_elastic_beanstalk.types.environment_name.EnvironmentName"
    ]
    """<p>The name of the environment associated with this event.</p>"""
    platform_arn: NotRequired["capo_elastic_beanstalk.types.platform_arn.PlatformArn"]
    """<p>The ARN of the platform version.</p>"""
    request_id: NotRequired["capo_elastic_beanstalk.types.request_id.RequestId"]
    """<p>The web service request ID for the activity of this event.</p>"""
    severity: NotRequired["capo_elastic_beanstalk.types.event_severity.EventSeverity"]
    """<p>The severity level of this event.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> EventDescription:
    out: EventDescription = {}  # type: ignore[typeddict-item]
    child_event_date = el.find("EventDate")
    if child_event_date is not None:
        import capo_elastic_beanstalk.types.event_date

        out["event_date"] = capo_elastic_beanstalk.types.event_date._deserialize_query(
            child_event_date
        )
    child_message = el.find("Message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    child_application_name = el.find("ApplicationName")
    if child_application_name is not None:
        out["application_name"] = str(child_application_name.text or "")
    child_version_label = el.find("VersionLabel")
    if child_version_label is not None:
        out["version_label"] = str(child_version_label.text or "")
    child_template_name = el.find("TemplateName")
    if child_template_name is not None:
        out["template_name"] = str(child_template_name.text or "")
    child_environment_name = el.find("EnvironmentName")
    if child_environment_name is not None:
        out["environment_name"] = str(child_environment_name.text or "")
    child_platform_arn = el.find("PlatformArn")
    if child_platform_arn is not None:
        out["platform_arn"] = str(child_platform_arn.text or "")
    child_request_id = el.find("RequestId")
    if child_request_id is not None:
        out["request_id"] = str(child_request_id.text or "")
    child_severity = el.find("Severity")
    if child_severity is not None:
        import capo_elastic_beanstalk.types.event_severity

        out["severity"] = (
            capo_elastic_beanstalk.types.event_severity._deserialize_query(
                child_severity
            )
        )
    return out
