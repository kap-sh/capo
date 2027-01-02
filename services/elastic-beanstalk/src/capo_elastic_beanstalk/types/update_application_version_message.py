"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#UpdateApplicationVersionMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.application_name
    import capo_elastic_beanstalk.types.description
    import capo_elastic_beanstalk.types.version_label


class UpdateApplicationVersionMessage(TypedDict, closed=True):
    application_name: "capo_elastic_beanstalk.types.application_name.ApplicationName"
    """<p>The name of the application associated with this version.</p> <p> If no application is found with this name, <code>UpdateApplication</code> returns an <code>InvalidParameterValue</code> error.</p>"""
    version_label: "capo_elastic_beanstalk.types.version_label.VersionLabel"
    """<p>The name of the version to update.</p> <p>If no application version is found with this label, <code>UpdateApplication</code> returns an <code>InvalidParameterValue</code> error. </p>"""
    description: NotRequired["capo_elastic_beanstalk.types.description.Description"]
    """<p>A new description for this version.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: UpdateApplicationVersionMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}ApplicationName", str(value["application_name"])))
    pairs.append((f"{key_prefix}VersionLabel", str(value["version_label"])))
    if "description" in value:
        pairs.append((f"{key_prefix}Description", str(value["description"])))
