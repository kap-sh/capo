"""Generated from Smithy shape ``com.amazonaws.glue#DataLakePrincipal``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.data_lake_principal_string


class DataLakePrincipal(TypedDict, closed=True):
    data_lake_principal_identifier: NotRequired[
        "capo_glue.types.data_lake_principal_string.DataLakePrincipalString"
    ]
    """<p>An identifier for the Lake Formation principal.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DataLakePrincipal) -> dict:
    out: dict = {}
    if "data_lake_principal_identifier" in value:
        out["DataLakePrincipalIdentifier"] = value["data_lake_principal_identifier"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> DataLakePrincipal:
    out: DataLakePrincipal = {}  # type: ignore[typeddict-item]
    if data.get("DataLakePrincipalIdentifier") is not None:
        out["data_lake_principal_identifier"] = data["DataLakePrincipalIdentifier"]
    return out
