"""Generated from Smithy shape ``com.amazonaws.entityresolution#ProviderIntermediateDataAccessConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_entityresolution.types.aws_account_id_list
    import capo_entityresolution.types.required_bucket_actions_list


class ProviderIntermediateDataAccessConfiguration(TypedDict, closed=True):
    aws_account_ids: NotRequired[
        "capo_entityresolution.types.aws_account_id_list.AwsAccountIdList"
    ]
    """<p>The Amazon Web Services account that provider can use to read or write data into the customer's intermediate S3 bucket.</p>"""
    required_bucket_actions: NotRequired[
        "capo_entityresolution.types.required_bucket_actions_list.RequiredBucketActionsList"
    ]
    """<p>The S3 bucket actions that the provider requires permission for.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProviderIntermediateDataAccessConfiguration:
    out: ProviderIntermediateDataAccessConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("awsAccountIds") is not None:
        import capo_entityresolution.types.aws_account_id_list

        out["aws_account_ids"] = (
            capo_entityresolution.types.aws_account_id_list._deserialize_json(
                data["awsAccountIds"]
            )
        )
    if data.get("requiredBucketActions") is not None:
        import capo_entityresolution.types.required_bucket_actions_list

        out["required_bucket_actions"] = (
            capo_entityresolution.types.required_bucket_actions_list._deserialize_json(
                data["requiredBucketActions"]
            )
        )
    return out
