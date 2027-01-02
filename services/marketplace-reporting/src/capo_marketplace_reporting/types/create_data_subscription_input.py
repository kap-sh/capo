"""Generated from Smithy shape ``com.amazonaws.marketplacereporting#CreateDataSubscriptionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_reporting.types.client_token
    import capo_marketplace_reporting.types.delivery_method
    import capo_marketplace_reporting.types.kms_key_arn
    import capo_marketplace_reporting.types.s3_bucket_arn
    import capo_marketplace_reporting.types.seller_dataset_identifier
    import capo_marketplace_reporting.types.tag_map


class CreateDataSubscriptionInput(TypedDict, closed=True):
    dataset_identifier: "capo_marketplace_reporting.types.seller_dataset_identifier.SellerDatasetIdentifier"
    """The ARN of the seller dataset to subscribe to. The account in the ARN must be the calling account."""
    delivery_method: "capo_marketplace_reporting.types.delivery_method.DeliveryMethod"
    """How the dataset is delivered."""
    s3_arn: "capo_marketplace_reporting.types.s3_bucket_arn.S3BucketArn"
    """The ARN of the S3 bucket in the caller's account that receives deliveries."""
    kms_key_arn: "capo_marketplace_reporting.types.kms_key_arn.KmsKeyArn"
    """The ARN of the caller-owned KMS key used to encrypt delivered objects."""
    client_token: NotRequired[
        "capo_marketplace_reporting.types.client_token.ClientToken"
    ]
    """A unique, case-sensitive identifier that ensures the idempotency of the request. Reusing a token within 24 hours with the same parameters returns the original subscription; reusing it with different parameters is rejected."""
    tags: NotRequired["capo_marketplace_reporting.types.tag_map.TagMap"]
    """Tags to apply to the new subscription. Up to 50 tags; key length 1-128, value length 0-256; keys beginning with the reserved `aws:` prefix are rejected."""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateDataSubscriptionInput) -> dict:
    out: dict = {}
    out["datasetIdentifier"] = value["dataset_identifier"]
    import capo_marketplace_reporting.types.delivery_method

    out["deliveryMethod"] = (
        capo_marketplace_reporting.types.delivery_method._serialize_json(
            value["delivery_method"]
        )
    )
    out["s3Arn"] = value["s3_arn"]
    out["kmsKeyArn"] = value["kms_key_arn"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "tags" in value:
        import capo_marketplace_reporting.types.tag_map

        out["tags"] = capo_marketplace_reporting.types.tag_map._serialize_json(
            value["tags"]
        )
    return out
