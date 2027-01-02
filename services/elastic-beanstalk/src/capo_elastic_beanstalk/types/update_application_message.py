"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#UpdateApplicationMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.application_name
    import capo_elastic_beanstalk.types.description


class UpdateApplicationMessage(TypedDict, closed=True):
    application_name: "capo_elastic_beanstalk.types.application_name.ApplicationName"
    """<p>The name of the application to update. If no such application is found, <code>UpdateApplication</code> returns an <code>InvalidParameterValue</code> error. </p>"""
    description: NotRequired["capo_elastic_beanstalk.types.description.Description"]
    """<p>A new description for the application.</p> <p>Default: If not specified, Elastic Beanstalk does not update the description.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: UpdateApplicationMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}ApplicationName", str(value["application_name"])))
    if "description" in value:
        pairs.append((f"{key_prefix}Description", str(value["description"])))
