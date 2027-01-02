"""Generated from Smithy shape ``com.amazonaws.partnercentralanalytics#CreateDataSubscriptionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_analytics.types.catalog
    import capo_partnercentral_analytics.types.client_token
    import capo_partnercentral_analytics.types.dataset_name
    import capo_partnercentral_analytics.types.delivery_method
    import capo_partnercentral_analytics.types.kms_key_arn
    import capo_partnercentral_analytics.types.s3_bucket_arn
    import capo_partnercentral_analytics.types.tag_map


class CreateDataSubscriptionInput(TypedDict, closed=True):
    catalog: "capo_partnercentral_analytics.types.catalog.Catalog"
    """The catalog the subscription belongs to."""
    dataset_name: "capo_partnercentral_analytics.types.dataset_name.DatasetName"
    """The name of the dataset to subscribe to."""
    delivery_method: (
        "capo_partnercentral_analytics.types.delivery_method.DeliveryMethod"
    )
    """How the dataset is delivered."""
    s3_arn: "capo_partnercentral_analytics.types.s3_bucket_arn.S3BucketArn"
    """The ARN of the S3 bucket in the caller's account that receives deliveries."""
    kms_key_arn: "capo_partnercentral_analytics.types.kms_key_arn.KmsKeyArn"
    """The ARN of the caller-owned KMS key used to encrypt delivered objects."""
    client_token: NotRequired[
        "capo_partnercentral_analytics.types.client_token.ClientToken"
    ]
    """A unique, case-sensitive identifier that ensures the idempotency of the request. Reusing a token within 24 hours with the same parameters returns the original subscription; reusing it with different parameters is rejected."""
    tags: NotRequired["capo_partnercentral_analytics.types.tag_map.TagMap"]
    """Optional tags to apply to the subscription at creation (tag-on-create). Up to 50 tags; key length 1-128, value length 0-256; keys beginning with the reserved `aws:` prefix are rejected. The backend authorizes the tags (aws:RequestTag / aws:TagKeys) and registers them with Tagris as part of the create."""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateDataSubscriptionInput) -> dict:
    out: dict = {}
    out["catalog"] = value["catalog"]
    out["datasetName"] = value["dataset_name"]
    import capo_partnercentral_analytics.types.delivery_method

    out["deliveryMethod"] = (
        capo_partnercentral_analytics.types.delivery_method._serialize_json(
            value["delivery_method"]
        )
    )
    out["s3Arn"] = value["s3_arn"]
    out["kmsKeyArn"] = value["kms_key_arn"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "tags" in value:
        import capo_partnercentral_analytics.types.tag_map

        out["tags"] = capo_partnercentral_analytics.types.tag_map._serialize_json(
            value["tags"]
        )
    return out
