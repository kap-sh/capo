"""Generated from Smithy shape ``com.amazonaws.healthlake#DescribeFHIRDatastoreResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_healthlake.errors import DeserializationError

if TYPE_CHECKING:
    import capo_healthlake.types.datastore_properties


class DescribeFHIRDatastoreResponse(TypedDict, closed=True):
    datastore_properties: (
        "capo_healthlake.types.datastore_properties.DatastoreProperties"
    )
    """<p>The data store properties.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DescribeFHIRDatastoreResponse:
    out: DescribeFHIRDatastoreResponse = {}  # type: ignore[typeddict-item]
    if data.get("DatastoreProperties") is not None:
        import capo_healthlake.types.datastore_properties

        out["datastore_properties"] = (
            capo_healthlake.types.datastore_properties._deserialize_aws_json_1_0(
                data["DatastoreProperties"]
            )
        )
    else:
        raise DeserializationError(
            "DescribeFHIRDatastoreResponse.datastore_properties required"
        )
    return out
