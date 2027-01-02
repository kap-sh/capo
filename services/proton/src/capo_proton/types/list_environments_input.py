"""Generated from Smithy shape ``com.amazonaws.proton#ListEnvironmentsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_proton.types.environment_template_filter_list
    import capo_proton.types.max_page_results
    import capo_proton.types.next_token


class ListEnvironmentsInput(TypedDict, closed=True):
    next_token: NotRequired["capo_proton.types.next_token.NextToken"]
    """<p>A token that indicates the location of the next environment in the array of environments, after the list of environments that was previously requested.</p>"""
    max_results: NotRequired["capo_proton.types.max_page_results.MaxPageResults"]
    """<p>The maximum number of environments to list.</p>"""
    environment_templates: NotRequired[
        "capo_proton.types.environment_template_filter_list.EnvironmentTemplateFilterList"
    ]
    """<p>An array of the versions of the environment template.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListEnvironmentsInput) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "environment_templates" in value:
        import capo_proton.types.environment_template_filter_list

        out["environmentTemplates"] = (
            capo_proton.types.environment_template_filter_list._serialize_aws_json_1_0(
                value["environment_templates"]
            )
        )
    return out
