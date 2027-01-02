"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#ApplicationDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.application_arn
    import capo_elastic_beanstalk.types.application_name
    import capo_elastic_beanstalk.types.application_resource_lifecycle_config
    import capo_elastic_beanstalk.types.configuration_template_names_list
    import capo_elastic_beanstalk.types.creation_date
    import capo_elastic_beanstalk.types.description
    import capo_elastic_beanstalk.types.update_date
    import capo_elastic_beanstalk.types.version_labels_list


class ApplicationDescription(TypedDict, closed=True):
    application_arn: NotRequired[
        "capo_elastic_beanstalk.types.application_arn.ApplicationArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the application.</p>"""
    application_name: NotRequired[
        "capo_elastic_beanstalk.types.application_name.ApplicationName"
    ]
    """<p>The name of the application.</p>"""
    description: NotRequired["capo_elastic_beanstalk.types.description.Description"]
    """<p>User-defined description of the application.</p>"""
    date_created: NotRequired["capo_elastic_beanstalk.types.creation_date.CreationDate"]
    """<p>The date when the application was created.</p>"""
    date_updated: NotRequired["capo_elastic_beanstalk.types.update_date.UpdateDate"]
    """<p>The date when the application was last modified.</p>"""
    versions: NotRequired[
        "capo_elastic_beanstalk.types.version_labels_list.VersionLabelsList"
    ]
    """<p>The names of the versions for this application.</p>"""
    configuration_templates: NotRequired[
        "capo_elastic_beanstalk.types.configuration_template_names_list.ConfigurationTemplateNamesList"
    ]
    """<p>The names of the configuration templates associated with this application.</p>"""
    resource_lifecycle_config: NotRequired[
        "capo_elastic_beanstalk.types.application_resource_lifecycle_config.ApplicationResourceLifecycleConfig"
    ]
    """<p>The lifecycle settings for the application.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ApplicationDescription:
    out: ApplicationDescription = {}  # type: ignore[typeddict-item]
    child_application_arn = el.find("ApplicationArn")
    if child_application_arn is not None:
        out["application_arn"] = str(child_application_arn.text or "")
    child_application_name = el.find("ApplicationName")
    if child_application_name is not None:
        out["application_name"] = str(child_application_name.text or "")
    child_description = el.find("Description")
    if child_description is not None:
        out["description"] = str(child_description.text or "")
    child_date_created = el.find("DateCreated")
    if child_date_created is not None:
        import capo_elastic_beanstalk.types.creation_date

        out["date_created"] = (
            capo_elastic_beanstalk.types.creation_date._deserialize_query(
                child_date_created
            )
        )
    child_date_updated = el.find("DateUpdated")
    if child_date_updated is not None:
        import capo_elastic_beanstalk.types.update_date

        out["date_updated"] = (
            capo_elastic_beanstalk.types.update_date._deserialize_query(
                child_date_updated
            )
        )
    child_versions = el.find("Versions")
    if child_versions is not None:
        import capo_elastic_beanstalk.types.version_labels_list

        out["versions"] = (
            capo_elastic_beanstalk.types.version_labels_list._deserialize_query(
                child_versions
            )
        )
    child_configuration_templates = el.find("ConfigurationTemplates")
    if child_configuration_templates is not None:
        import capo_elastic_beanstalk.types.configuration_template_names_list

        out["configuration_templates"] = (
            capo_elastic_beanstalk.types.configuration_template_names_list._deserialize_query(
                child_configuration_templates
            )
        )
    child_resource_lifecycle_config = el.find("ResourceLifecycleConfig")
    if child_resource_lifecycle_config is not None:
        import capo_elastic_beanstalk.types.application_resource_lifecycle_config

        out["resource_lifecycle_config"] = (
            capo_elastic_beanstalk.types.application_resource_lifecycle_config._deserialize_query(
                child_resource_lifecycle_config
            )
        )
    return out
