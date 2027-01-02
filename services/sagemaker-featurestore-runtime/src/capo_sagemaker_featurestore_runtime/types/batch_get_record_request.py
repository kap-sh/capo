"""Generated from Smithy shape ``com.amazonaws.sagemakerfeaturestoreruntime#BatchGetRecordRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker_featurestore_runtime.types.batch_get_record_identifiers
    import capo_sagemaker_featurestore_runtime.types.expiration_time_response


class BatchGetRecordRequest(TypedDict, closed=True):
    identifiers: NotRequired[
        "capo_sagemaker_featurestore_runtime.types.batch_get_record_identifiers.BatchGetRecordIdentifiers"
    ]
    """<p>A list containing the name or Amazon Resource Name (ARN) of the <code>FeatureGroup</code>, the list of names of <code>Feature</code>s to be retrieved, and the corresponding <code>RecordIdentifier</code> values as strings.</p>"""
    expiration_time_response: NotRequired[
        "capo_sagemaker_featurestore_runtime.types.expiration_time_response.ExpirationTimeResponse"
    ]
    """<p>Parameter to request <code>ExpiresAt</code> in response. If <code>Enabled</code>, <code>BatchGetRecord</code> will return the value of <code>ExpiresAt</code>, if it is not null. If <code>Disabled</code> and null, <code>BatchGetRecord</code> will return null.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchGetRecordRequest) -> dict:
    out: dict = {}
    if "identifiers" in value:
        import capo_sagemaker_featurestore_runtime.types.batch_get_record_identifiers

        out["Identifiers"] = (
            capo_sagemaker_featurestore_runtime.types.batch_get_record_identifiers._serialize_json(
                value["identifiers"]
            )
        )
    if "expiration_time_response" in value:
        import capo_sagemaker_featurestore_runtime.types.expiration_time_response

        out["ExpirationTimeResponse"] = (
            capo_sagemaker_featurestore_runtime.types.expiration_time_response._serialize_json(
                value["expiration_time_response"]
            )
        )
    return out
