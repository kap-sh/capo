"""Generated from Smithy shape ``com.amazonaws.glue#UpsertRedshiftTargetOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.enclosed_in_string_properties_min_one
    import capo_glue.types.enclosed_in_string_property


class UpsertRedshiftTargetOptions(TypedDict, closed=True):
    table_location: NotRequired[
        "capo_glue.types.enclosed_in_string_property.EnclosedInStringProperty"
    ]
    """<p>The physical location of the Redshift table.</p>"""
    connection_name: NotRequired[
        "capo_glue.types.enclosed_in_string_property.EnclosedInStringProperty"
    ]
    """<p>The name of the connection to use to write to Redshift.</p>"""
    upsert_keys: NotRequired[
        "capo_glue.types.enclosed_in_string_properties_min_one.EnclosedInStringPropertiesMinOne"
    ]
    """<p>The keys used to determine whether to perform an update or insert.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpsertRedshiftTargetOptions) -> dict:
    out: dict = {}
    if "table_location" in value:
        out["TableLocation"] = value["table_location"]
    if "connection_name" in value:
        out["ConnectionName"] = value["connection_name"]
    if "upsert_keys" in value:
        import capo_glue.types.enclosed_in_string_properties_min_one

        out["UpsertKeys"] = (
            capo_glue.types.enclosed_in_string_properties_min_one._serialize_aws_json_1_1(
                value["upsert_keys"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> UpsertRedshiftTargetOptions:
    out: UpsertRedshiftTargetOptions = {}  # type: ignore[typeddict-item]
    if data.get("TableLocation") is not None:
        out["table_location"] = data["TableLocation"]
    if data.get("ConnectionName") is not None:
        out["connection_name"] = data["ConnectionName"]
    if data.get("UpsertKeys") is not None:
        import capo_glue.types.enclosed_in_string_properties_min_one

        out["upsert_keys"] = (
            capo_glue.types.enclosed_in_string_properties_min_one._deserialize_aws_json_1_1(
                data["UpsertKeys"]
            )
        )
    return out
