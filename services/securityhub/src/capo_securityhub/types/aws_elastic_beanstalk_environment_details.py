"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsElasticBeanstalkEnvironmentDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.aws_elastic_beanstalk_environment_environment_links
    import capo_securityhub.types.aws_elastic_beanstalk_environment_option_settings
    import capo_securityhub.types.aws_elastic_beanstalk_environment_tier
    import capo_securityhub.types.non_empty_string


class AwsElasticBeanstalkEnvironmentDetails(TypedDict, closed=True):
    application_name: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The name of the application that is associated with the environment.</p>"""
    cname: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The URL to the CNAME for this environment.</p>"""
    date_created: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The creation date for this environment.</p>"""
    date_updated: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The date when this environment was last modified.</p>"""
    description: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>A description of the environment.</p>"""
    endpoint_url: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>For load-balanced, autoscaling environments, the URL to the load balancer. For single-instance environments, the IP address of the instance.</p>"""
    environment_arn: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The ARN of the environment.</p>"""
    environment_id: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The identifier of the environment.</p>"""
    environment_links: NotRequired[
        "capo_securityhub.types.aws_elastic_beanstalk_environment_environment_links.AwsElasticBeanstalkEnvironmentEnvironmentLinks"
    ]
    """<p>Links to other environments in the same group.</p>"""
    environment_name: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The name of the environment.</p>"""
    option_settings: NotRequired[
        "capo_securityhub.types.aws_elastic_beanstalk_environment_option_settings.AwsElasticBeanstalkEnvironmentOptionSettings"
    ]
    """<p>The configuration setting for the environment.</p>"""
    platform_arn: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The ARN of the platform version for the environment.</p>"""
    solution_stack_name: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The name of the solution stack that is deployed with the environment.</p>"""
    status: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The current operational status of the environment. Valid values are as follows:</p> <ul> <li> <p> <code>Aborting</code> </p> </li> <li> <p> <code>Launching</code> </p> </li> <li> <p> <code>LinkingFrom</code> </p> </li> <li> <p> <code>LinkingTo</code> </p> </li> <li> <p> <code>Ready</code> </p> </li> <li> <p> <code>Terminated</code> </p> </li> <li> <p> <code>Terminating</code> </p> </li> <li> <p> <code>Updating</code> </p> </li> </ul>"""
    tier: NotRequired[
        "capo_securityhub.types.aws_elastic_beanstalk_environment_tier.AwsElasticBeanstalkEnvironmentTier"
    ]
    """<p>The tier of the environment.</p>"""
    version_label: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The application version of the environment.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsElasticBeanstalkEnvironmentDetails) -> dict:
    out: dict = {}
    if "application_name" in value:
        out["ApplicationName"] = value["application_name"]
    if "cname" in value:
        out["Cname"] = value["cname"]
    if "date_created" in value:
        out["DateCreated"] = value["date_created"]
    if "date_updated" in value:
        out["DateUpdated"] = value["date_updated"]
    if "description" in value:
        out["Description"] = value["description"]
    if "endpoint_url" in value:
        out["EndpointUrl"] = value["endpoint_url"]
    if "environment_arn" in value:
        out["EnvironmentArn"] = value["environment_arn"]
    if "environment_id" in value:
        out["EnvironmentId"] = value["environment_id"]
    if "environment_links" in value:
        import capo_securityhub.types.aws_elastic_beanstalk_environment_environment_links

        out["EnvironmentLinks"] = (
            capo_securityhub.types.aws_elastic_beanstalk_environment_environment_links._serialize_json(
                value["environment_links"]
            )
        )
    if "environment_name" in value:
        out["EnvironmentName"] = value["environment_name"]
    if "option_settings" in value:
        import capo_securityhub.types.aws_elastic_beanstalk_environment_option_settings

        out["OptionSettings"] = (
            capo_securityhub.types.aws_elastic_beanstalk_environment_option_settings._serialize_json(
                value["option_settings"]
            )
        )
    if "platform_arn" in value:
        out["PlatformArn"] = value["platform_arn"]
    if "solution_stack_name" in value:
        out["SolutionStackName"] = value["solution_stack_name"]
    if "status" in value:
        out["Status"] = value["status"]
    if "tier" in value:
        import capo_securityhub.types.aws_elastic_beanstalk_environment_tier

        out["Tier"] = (
            capo_securityhub.types.aws_elastic_beanstalk_environment_tier._serialize_json(
                value["tier"]
            )
        )
    if "version_label" in value:
        out["VersionLabel"] = value["version_label"]
    return out


def _deserialize_json(data: dict) -> AwsElasticBeanstalkEnvironmentDetails:
    out: AwsElasticBeanstalkEnvironmentDetails = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationName") is not None:
        out["application_name"] = data["ApplicationName"]
    if data.get("Cname") is not None:
        out["cname"] = data["Cname"]
    if data.get("DateCreated") is not None:
        out["date_created"] = data["DateCreated"]
    if data.get("DateUpdated") is not None:
        out["date_updated"] = data["DateUpdated"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("EndpointUrl") is not None:
        out["endpoint_url"] = data["EndpointUrl"]
    if data.get("EnvironmentArn") is not None:
        out["environment_arn"] = data["EnvironmentArn"]
    if data.get("EnvironmentId") is not None:
        out["environment_id"] = data["EnvironmentId"]
    if data.get("EnvironmentLinks") is not None:
        import capo_securityhub.types.aws_elastic_beanstalk_environment_environment_links

        out["environment_links"] = (
            capo_securityhub.types.aws_elastic_beanstalk_environment_environment_links._deserialize_json(
                data["EnvironmentLinks"]
            )
        )
    if data.get("EnvironmentName") is not None:
        out["environment_name"] = data["EnvironmentName"]
    if data.get("OptionSettings") is not None:
        import capo_securityhub.types.aws_elastic_beanstalk_environment_option_settings

        out["option_settings"] = (
            capo_securityhub.types.aws_elastic_beanstalk_environment_option_settings._deserialize_json(
                data["OptionSettings"]
            )
        )
    if data.get("PlatformArn") is not None:
        out["platform_arn"] = data["PlatformArn"]
    if data.get("SolutionStackName") is not None:
        out["solution_stack_name"] = data["SolutionStackName"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("Tier") is not None:
        import capo_securityhub.types.aws_elastic_beanstalk_environment_tier

        out["tier"] = (
            capo_securityhub.types.aws_elastic_beanstalk_environment_tier._deserialize_json(
                data["Tier"]
            )
        )
    if data.get("VersionLabel") is not None:
        out["version_label"] = data["VersionLabel"]
    return out
