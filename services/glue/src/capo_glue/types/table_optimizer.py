"""Generated from Smithy shape ``com.amazonaws.glue#TableOptimizer``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.configuration_source
    import capo_glue.types.table_optimizer_configuration
    import capo_glue.types.table_optimizer_run
    import capo_glue.types.table_optimizer_type


class TableOptimizer(TypedDict, closed=True):
    type: NotRequired["capo_glue.types.table_optimizer_type.TableOptimizerType"]
    """<p>The type of table optimizer. The valid values are:</p> <ul> <li> <p> <code>compaction</code>: for managing compaction with a table optimizer.</p> </li> <li> <p> <code>retention</code>: for managing the retention of snapshot with a table optimizer.</p> </li> <li> <p> <code>orphan_file_deletion</code>: for managing the deletion of orphan files with a table optimizer.</p> </li> </ul>"""
    configuration: NotRequired[
        "capo_glue.types.table_optimizer_configuration.TableOptimizerConfiguration"
    ]
    """<p>A <code>TableOptimizerConfiguration</code> object that was specified when creating or updating a table optimizer.</p>"""
    last_run: NotRequired["capo_glue.types.table_optimizer_run.TableOptimizerRun"]
    """<p>A <code>TableOptimizerRun</code> object representing the last run of the table optimizer.</p>"""
    configuration_source: NotRequired[
        "capo_glue.types.configuration_source.ConfigurationSource"
    ]
    """<p> Specifies the source of the optimizer configuration. This indicates how the table optimizer was configured and which entity or service initiated the configuration. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TableOptimizer:
    out: TableOptimizer = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        import capo_glue.types.table_optimizer_type

        out["type"] = capo_glue.types.table_optimizer_type._deserialize_aws_json_1_1(
            data["type"]
        )
    if data.get("configuration") is not None:
        import capo_glue.types.table_optimizer_configuration

        out["configuration"] = (
            capo_glue.types.table_optimizer_configuration._deserialize_aws_json_1_1(
                data["configuration"]
            )
        )
    if data.get("lastRun") is not None:
        import capo_glue.types.table_optimizer_run

        out["last_run"] = capo_glue.types.table_optimizer_run._deserialize_aws_json_1_1(
            data["lastRun"]
        )
    if data.get("configurationSource") is not None:
        import capo_glue.types.configuration_source

        out["configuration_source"] = (
            capo_glue.types.configuration_source._deserialize_aws_json_1_1(
                data["configurationSource"]
            )
        )
    return out
