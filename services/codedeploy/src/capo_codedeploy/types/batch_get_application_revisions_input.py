"""Generated from Smithy shape ``com.amazonaws.codedeploy#BatchGetApplicationRevisionsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codedeploy.types.application_name
    import capo_codedeploy.types.revision_location_list


class BatchGetApplicationRevisionsInput(TypedDict, closed=True):
    application_name: "capo_codedeploy.types.application_name.ApplicationName"
    """<p>The name of an CodeDeploy application about which to get revision information.</p>"""
    revisions: "capo_codedeploy.types.revision_location_list.RevisionLocationList"
    """<p>An array of <code>RevisionLocation</code> objects that specify information to get about the application revisions, including type and location. The maximum number of <code>RevisionLocation</code> objects you can specify is 25.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchGetApplicationRevisionsInput) -> dict:
    out: dict = {}
    out["applicationName"] = value["application_name"]
    import capo_codedeploy.types.revision_location_list

    out["revisions"] = (
        capo_codedeploy.types.revision_location_list._serialize_aws_json_1_1(
            value["revisions"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: BatchGetApplicationRevisionsInput) -> dict:
    out: dict = {}
    out["applicationName"] = value["application_name"]
    import capo_codedeploy.types.revision_location_list

    out["revisions"] = capo_codedeploy.types.revision_location_list._serialize_cbor(
        value["revisions"]
    )
    return out
