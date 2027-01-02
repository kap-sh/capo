"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#StartEngagementFromOpportunityTaskRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.aws_submission
    import capo_partnercentral_selling.types.catalog_identifier
    import capo_partnercentral_selling.types.client_token
    import capo_partnercentral_selling.types.opportunity_identifier
    import capo_partnercentral_selling.types.tag_list


class StartEngagementFromOpportunityTaskRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier"
    """<p>Specifies the catalog in which the engagement is tracked. Acceptable values include <code>AWS</code> for production and <code>Sandbox</code> for testing environments.</p>"""
    client_token: "capo_partnercentral_selling.types.client_token.ClientToken"
    """<p>A unique token provided by the client to help ensure the idempotency of the request. It helps prevent the same task from being performed multiple times.</p>"""
    identifier: (
        "capo_partnercentral_selling.types.opportunity_identifier.OpportunityIdentifier"
    )
    """<p>The unique identifier of the opportunity from which the engagement task is to be initiated. This helps ensure that the task is applied to the correct opportunity.</p>"""
    aws_submission: "capo_partnercentral_selling.types.aws_submission.AwsSubmission"
    """<p>Specifies the level of AWS involvement for the opportunity. The value includes the involvement type and the visibility of that involvement.</p>"""
    tags: NotRequired["capo_partnercentral_selling.types.tag_list.TagList"]
    """<p>A map of the key-value pairs of the tag or tags to assign.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: StartEngagementFromOpportunityTaskRequest) -> dict:
    out: dict = {}
    out["Catalog"] = value["catalog"]
    out["ClientToken"] = value["client_token"]
    out["Identifier"] = value["identifier"]
    import capo_partnercentral_selling.types.aws_submission

    out["AwsSubmission"] = (
        capo_partnercentral_selling.types.aws_submission._serialize_aws_json_1_0(
            value["aws_submission"]
        )
    )
    if "tags" in value:
        import capo_partnercentral_selling.types.tag_list

        out["Tags"] = (
            capo_partnercentral_selling.types.tag_list._serialize_aws_json_1_0(
                value["tags"]
            )
        )
    return out
