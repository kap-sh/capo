"""Generated from Smithy shape ``com.amazonaws.glue#CompactionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.iceberg_compaction_configuration


class CompactionConfiguration(TypedDict, closed=True):
    iceberg_configuration: NotRequired[
        "capo_glue.types.iceberg_compaction_configuration.IcebergCompactionConfiguration"
    ]
    """<p>The configuration for an Iceberg compaction optimizer.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CompactionConfiguration) -> dict:
    out: dict = {}
    if "iceberg_configuration" in value:
        import capo_glue.types.iceberg_compaction_configuration

        out["icebergConfiguration"] = (
            capo_glue.types.iceberg_compaction_configuration._serialize_aws_json_1_1(
                value["iceberg_configuration"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> CompactionConfiguration:
    out: CompactionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("icebergConfiguration") is not None:
        import capo_glue.types.iceberg_compaction_configuration

        out["iceberg_configuration"] = (
            capo_glue.types.iceberg_compaction_configuration._deserialize_aws_json_1_1(
                data["icebergConfiguration"]
            )
        )
    return out
