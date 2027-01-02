"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#SwapEnvironmentCNAMEsMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.environment_id
    import capo_elastic_beanstalk.types.environment_name


class SwapEnvironmentCNAMEsMessage(TypedDict, closed=True):
    source_environment_id: NotRequired[
        "capo_elastic_beanstalk.types.environment_id.EnvironmentId"
    ]
    """<p>The ID of the source environment.</p> <p> Condition: You must specify at least the <code>SourceEnvironmentID</code> or the <code>SourceEnvironmentName</code>. You may also specify both. If you specify the <code>SourceEnvironmentId</code>, you must specify the <code>DestinationEnvironmentId</code>. </p>"""
    source_environment_name: NotRequired[
        "capo_elastic_beanstalk.types.environment_name.EnvironmentName"
    ]
    """<p>The name of the source environment.</p> <p> Condition: You must specify at least the <code>SourceEnvironmentID</code> or the <code>SourceEnvironmentName</code>. You may also specify both. If you specify the <code>SourceEnvironmentName</code>, you must specify the <code>DestinationEnvironmentName</code>. </p>"""
    destination_environment_id: NotRequired[
        "capo_elastic_beanstalk.types.environment_id.EnvironmentId"
    ]
    """<p>The ID of the destination environment.</p> <p> Condition: You must specify at least the <code>DestinationEnvironmentID</code> or the <code>DestinationEnvironmentName</code>. You may also specify both. You must specify the <code>SourceEnvironmentId</code> with the <code>DestinationEnvironmentId</code>. </p>"""
    destination_environment_name: NotRequired[
        "capo_elastic_beanstalk.types.environment_name.EnvironmentName"
    ]
    """<p>The name of the destination environment.</p> <p> Condition: You must specify at least the <code>DestinationEnvironmentID</code> or the <code>DestinationEnvironmentName</code>. You may also specify both. You must specify the <code>SourceEnvironmentName</code> with the <code>DestinationEnvironmentName</code>. </p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: SwapEnvironmentCNAMEsMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "source_environment_id" in value:
        pairs.append(
            (f"{key_prefix}SourceEnvironmentId", str(value["source_environment_id"]))
        )
    if "source_environment_name" in value:
        pairs.append(
            (
                f"{key_prefix}SourceEnvironmentName",
                str(value["source_environment_name"]),
            )
        )
    if "destination_environment_id" in value:
        pairs.append(
            (
                f"{key_prefix}DestinationEnvironmentId",
                str(value["destination_environment_id"]),
            )
        )
    if "destination_environment_name" in value:
        pairs.append(
            (
                f"{key_prefix}DestinationEnvironmentName",
                str(value["destination_environment_name"]),
            )
        )
