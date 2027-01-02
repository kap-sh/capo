"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#ApplicationVersionDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.application_name
    import capo_elastic_beanstalk.types.application_version_arn
    import capo_elastic_beanstalk.types.application_version_proccess
    import capo_elastic_beanstalk.types.application_version_status
    import capo_elastic_beanstalk.types.creation_date
    import capo_elastic_beanstalk.types.description
    import capo_elastic_beanstalk.types.image_build_configuration
    import capo_elastic_beanstalk.types.image_source
    import capo_elastic_beanstalk.types.s3_location
    import capo_elastic_beanstalk.types.source_build_information
    import capo_elastic_beanstalk.types.string
    import capo_elastic_beanstalk.types.update_date
    import capo_elastic_beanstalk.types.version_label


class ApplicationVersionDescription(TypedDict, closed=True):
    application_version_arn: NotRequired[
        "capo_elastic_beanstalk.types.application_version_arn.ApplicationVersionArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the application version.</p>"""
    application_name: NotRequired[
        "capo_elastic_beanstalk.types.application_name.ApplicationName"
    ]
    """<p>The name of the application to which the application version belongs.</p>"""
    description: NotRequired["capo_elastic_beanstalk.types.description.Description"]
    """<p>The description of the application version.</p>"""
    version_label: NotRequired[
        "capo_elastic_beanstalk.types.version_label.VersionLabel"
    ]
    """<p>A unique identifier for the application version.</p>"""
    source_build_information: NotRequired[
        "capo_elastic_beanstalk.types.source_build_information.SourceBuildInformation"
    ]
    """<p>If the version's source code was retrieved from CodeCommit, the location of the source code for the application version.</p>"""
    build_arn: NotRequired["capo_elastic_beanstalk.types.string.String"]
    """<p>Reference to the artifact from the CodeBuild build.</p>"""
    source_bundle: NotRequired["capo_elastic_beanstalk.types.s3_location.S3Location"]
    """<p>The storage location of the application version's source bundle in Amazon S3.</p>"""
    image_source: NotRequired["capo_elastic_beanstalk.types.image_source.ImageSource"]
    """<p>The location of the container image for the application version.</p> <p>For an application version created from an image you provide, this is that image. For one that Elastic Beanstalk builds from your source bundle, Elastic Beanstalk fills this in with the image it pushed after the build succeeds.</p>"""
    image_build_configuration: NotRequired[
        "capo_elastic_beanstalk.types.image_build_configuration.ImageBuildConfiguration"
    ]
    """<p>The settings that Elastic Beanstalk uses to build a container image from the source bundle of the application version. Not present for an application version created from an image you provide.</p>"""
    process: NotRequired[
        "capo_elastic_beanstalk.types.application_version_proccess.ApplicationVersionProccess"
    ]
    """<p>Indicates whether Elastic Beanstalk pre-processed and validated the environment manifest (<code>env.yaml</code>) and configuration files (<code>*.config</code> files in the <code>.ebextensions</code> folder) in the source bundle of the application version.</p>"""
    date_created: NotRequired["capo_elastic_beanstalk.types.creation_date.CreationDate"]
    """<p>The creation date of the application version.</p>"""
    date_updated: NotRequired["capo_elastic_beanstalk.types.update_date.UpdateDate"]
    """<p>The last modified date of the application version.</p>"""
    status: NotRequired[
        "capo_elastic_beanstalk.types.application_version_status.ApplicationVersionStatus"
    ]
    """<p>The processing status of the application version. Reflects the state of the application version during its creation. Many of the values are only applicable if you specified <code>True</code> for the <code>Process</code> parameter of the <code>CreateApplicationVersion</code> action. The following list describes the possible values.</p> <ul> <li> <p> <code>Unprocessed</code> – Application version wasn't pre-processed or validated. Elastic Beanstalk will validate configuration files during deployment of the application version to an environment.</p> </li> <li> <p> <code>Processing</code> – Elastic Beanstalk is currently processing the application version.</p> </li> <li> <p> <code>Building</code> – Application version is currently undergoing an CodeBuild build.</p> </li> <li> <p> <code>Processed</code> – Elastic Beanstalk was successfully pre-processed and validated.</p> </li> <li> <p> <code>Failed</code> – Either the CodeBuild build failed or configuration files didn't pass validation. This application version isn't usable.</p> </li> </ul>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ApplicationVersionDescription:
    out: ApplicationVersionDescription = {}  # type: ignore[typeddict-item]
    child_application_version_arn = el.find("ApplicationVersionArn")
    if child_application_version_arn is not None:
        out["application_version_arn"] = str(child_application_version_arn.text or "")
    child_application_name = el.find("ApplicationName")
    if child_application_name is not None:
        out["application_name"] = str(child_application_name.text or "")
    child_description = el.find("Description")
    if child_description is not None:
        out["description"] = str(child_description.text or "")
    child_version_label = el.find("VersionLabel")
    if child_version_label is not None:
        out["version_label"] = str(child_version_label.text or "")
    child_source_build_information = el.find("SourceBuildInformation")
    if child_source_build_information is not None:
        import capo_elastic_beanstalk.types.source_build_information

        out["source_build_information"] = (
            capo_elastic_beanstalk.types.source_build_information._deserialize_query(
                child_source_build_information
            )
        )
    child_build_arn = el.find("BuildArn")
    if child_build_arn is not None:
        out["build_arn"] = str(child_build_arn.text or "")
    child_source_bundle = el.find("SourceBundle")
    if child_source_bundle is not None:
        import capo_elastic_beanstalk.types.s3_location

        out["source_bundle"] = (
            capo_elastic_beanstalk.types.s3_location._deserialize_query(
                child_source_bundle
            )
        )
    child_image_source = el.find("ImageSource")
    if child_image_source is not None:
        import capo_elastic_beanstalk.types.image_source

        out["image_source"] = (
            capo_elastic_beanstalk.types.image_source._deserialize_query(
                child_image_source
            )
        )
    child_image_build_configuration = el.find("ImageBuildConfiguration")
    if child_image_build_configuration is not None:
        import capo_elastic_beanstalk.types.image_build_configuration

        out["image_build_configuration"] = (
            capo_elastic_beanstalk.types.image_build_configuration._deserialize_query(
                child_image_build_configuration
            )
        )
    child_process = el.find("Process")
    if child_process is not None:
        out["process"] = (child_process.text or "").lower() == "true"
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
    child_status = el.find("Status")
    if child_status is not None:
        import capo_elastic_beanstalk.types.application_version_status

        out["status"] = (
            capo_elastic_beanstalk.types.application_version_status._deserialize_query(
                child_status
            )
        )
    return out
