"""Generated from Smithy shape ``com.amazonaws.pinpoint#RecommenderConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__integer
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.map_of__string


class RecommenderConfigurationResponse(TypedDict, closed=True):
    attributes: NotRequired["capo_pinpoint.types.map_of__string.MapOf__string"]
    """<p>A map that defines 1-10 custom endpoint or user attributes, depending on the value for the RecommendationProviderIdType property. Each of these attributes temporarily stores a recommended item that's retrieved from the recommender model and sent to an AWS Lambda function for additional processing. Each attribute can be used as a message variable in a message template.</p> <p>This value is null if the configuration doesn't invoke an AWS Lambda function (RecommendationTransformerUri) to perform additional processing of recommendation data.</p>"""
    creation_date: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The date, in extended ISO 8601 format, when the configuration was created for the recommender model.</p>"""
    description: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The custom description of the configuration for the recommender model.</p>"""
    id: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The unique identifier for the recommender model configuration.</p>"""
    last_modified_date: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The date, in extended ISO 8601 format, when the configuration for the recommender model was last modified.</p>"""
    name: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The custom name of the configuration for the recommender model.</p>"""
    recommendation_provider_id_type: NotRequired[
        "capo_pinpoint.types.__string.__string"
    ]
    """<p>The type of Amazon Pinpoint ID that's associated with unique user IDs in the recommender model. This value enables the model to use attribute and event data that’s specific to a particular endpoint or user in an Amazon Pinpoint application. Possible values are:</p> <ul><li><p>PINPOINT_ENDPOINT_ID - Each user in the model is associated with a particular endpoint in Amazon Pinpoint. The data is correlated based on endpoint IDs in Amazon Pinpoint. This is the default value.</p></li> <li><p>PINPOINT_USER_ID - Each user in the model is associated with a particular user and endpoint in Amazon Pinpoint. The data is correlated based on user IDs in Amazon Pinpoint. If this value is specified, an endpoint definition in Amazon Pinpoint has to specify both a user ID (UserId) and an endpoint ID. Otherwise, messages won’t be sent to the user's endpoint.</p></li></ul>"""
    recommendation_provider_role_arn: NotRequired[
        "capo_pinpoint.types.__string.__string"
    ]
    """<p>The Amazon Resource Name (ARN) of the AWS Identity and Access Management (IAM) role that authorizes Amazon Pinpoint to retrieve recommendation data from the recommender model.</p>"""
    recommendation_provider_uri: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the recommender model that Amazon Pinpoint retrieves the recommendation data from. This value is the ARN of an Amazon Personalize campaign.</p>"""
    recommendation_transformer_uri: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The name or Amazon Resource Name (ARN) of the AWS Lambda function that Amazon Pinpoint invokes to perform additional processing of recommendation data that it retrieves from the recommender model.</p>"""
    recommendations_display_name: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The custom display name for the standard endpoint or user attribute (RecommendationItems) that temporarily stores recommended items for each endpoint or user, depending on the value for the RecommendationProviderIdType property. This name appears in the <b>Attribute finder</b> of the template editor on the Amazon Pinpoint console.</p> <p>This value is null if the configuration doesn't invoke an AWS Lambda function (RecommendationTransformerUri) to perform additional processing of recommendation data.</p>"""
    recommendations_per_message: NotRequired["capo_pinpoint.types.__integer.__integer"]
    """<p>The number of recommended items that are retrieved from the model for each endpoint or user, depending on the value for the RecommendationProviderIdType property. This number determines how many recommended items are available for use in message variables.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RecommenderConfigurationResponse:
    out: RecommenderConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("Attributes") is not None:
        import capo_pinpoint.types.map_of__string

        out["attributes"] = capo_pinpoint.types.map_of__string._deserialize_json(
            data["Attributes"]
        )
    if data.get("CreationDate") is not None:
        out["creation_date"] = data["CreationDate"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("LastModifiedDate") is not None:
        out["last_modified_date"] = data["LastModifiedDate"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("RecommendationProviderIdType") is not None:
        out["recommendation_provider_id_type"] = data["RecommendationProviderIdType"]
    if data.get("RecommendationProviderRoleArn") is not None:
        out["recommendation_provider_role_arn"] = data["RecommendationProviderRoleArn"]
    if data.get("RecommendationProviderUri") is not None:
        out["recommendation_provider_uri"] = data["RecommendationProviderUri"]
    if data.get("RecommendationTransformerUri") is not None:
        out["recommendation_transformer_uri"] = data["RecommendationTransformerUri"]
    if data.get("RecommendationsDisplayName") is not None:
        out["recommendations_display_name"] = data["RecommendationsDisplayName"]
    if data.get("RecommendationsPerMessage") is not None:
        out["recommendations_per_message"] = data["RecommendationsPerMessage"]
    return out
