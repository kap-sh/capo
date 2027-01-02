"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#ConfigurationOptionsDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.configuration_option_descriptions_list
    import capo_elastic_beanstalk.types.platform_arn
    import capo_elastic_beanstalk.types.solution_stack_name


class ConfigurationOptionsDescription(TypedDict, closed=True):
    solution_stack_name: NotRequired[
        "capo_elastic_beanstalk.types.solution_stack_name.SolutionStackName"
    ]
    """<p>The name of the solution stack these configuration options belong to.</p>"""
    platform_arn: NotRequired["capo_elastic_beanstalk.types.platform_arn.PlatformArn"]
    """<p>The ARN of the platform version.</p>"""
    options: NotRequired[
        "capo_elastic_beanstalk.types.configuration_option_descriptions_list.ConfigurationOptionDescriptionsList"
    ]
    """<p> A list of <a>ConfigurationOptionDescription</a>. </p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ConfigurationOptionsDescription:
    out: ConfigurationOptionsDescription = {}  # type: ignore[typeddict-item]
    child_solution_stack_name = el.find("SolutionStackName")
    if child_solution_stack_name is not None:
        out["solution_stack_name"] = str(child_solution_stack_name.text or "")
    child_platform_arn = el.find("PlatformArn")
    if child_platform_arn is not None:
        out["platform_arn"] = str(child_platform_arn.text or "")
    child_options = el.find("Options")
    if child_options is not None:
        import capo_elastic_beanstalk.types.configuration_option_descriptions_list

        out["options"] = (
            capo_elastic_beanstalk.types.configuration_option_descriptions_list._deserialize_query(
                child_options
            )
        )
    return out
