"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#DeleteApplicationVersionMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.application_name
    import capo_elastic_beanstalk.types.delete_source_bundle
    import capo_elastic_beanstalk.types.version_label


class DeleteApplicationVersionMessage(TypedDict, closed=True):
    application_name: "capo_elastic_beanstalk.types.application_name.ApplicationName"
    """<p>The name of the application to which the version belongs.</p>"""
    version_label: "capo_elastic_beanstalk.types.version_label.VersionLabel"
    """<p>The label of the version to delete.</p>"""
    delete_source_bundle: NotRequired[
        "capo_elastic_beanstalk.types.delete_source_bundle.DeleteSourceBundle"
    ]
    """<p>Set to <code>true</code> to delete the source bundle from your storage bucket. Otherwise, the application version is deleted only from Elastic Beanstalk and the source bundle remains in Amazon S3.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteApplicationVersionMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}ApplicationName", str(value["application_name"])))
    pairs.append((f"{key_prefix}VersionLabel", str(value["version_label"])))
    if "delete_source_bundle" in value:
        pairs.append(
            (
                f"{key_prefix}DeleteSourceBundle",
                "true" if value["delete_source_bundle"] else "false",
            )
        )
