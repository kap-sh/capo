"""Generated from Smithy shape ``com.amazonaws.redshift#CreateSnapshotScheduleMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.boolean_optional
    import capo_redshift.types.integer_optional
    import capo_redshift.types.schedule_definition_list
    import capo_redshift.types.string
    import capo_redshift.types.tag_list


class CreateSnapshotScheduleMessage(TypedDict, closed=True):
    schedule_definitions: NotRequired[
        "capo_redshift.types.schedule_definition_list.ScheduleDefinitionList"
    ]
    """<p>The definition of the snapshot schedule. The definition is made up of schedule expressions, for example "cron(30 12 *)" or "rate(12 hours)". </p>"""
    schedule_identifier: NotRequired["capo_redshift.types.string.String"]
    """<p>A unique identifier for a snapshot schedule. Only alphanumeric characters are allowed for the identifier.</p>"""
    schedule_description: NotRequired["capo_redshift.types.string.String"]
    """<p>The description of the snapshot schedule.</p>"""
    tags: NotRequired["capo_redshift.types.tag_list.TagList"]
    """<p>An optional set of tags you can use to search for the schedule.</p>"""
    dry_run: NotRequired["capo_redshift.types.boolean_optional.BooleanOptional"]
    """<p></p>"""
    next_invocations: NotRequired[
        "capo_redshift.types.integer_optional.IntegerOptional"
    ]
    """<p></p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CreateSnapshotScheduleMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "schedule_definitions" in value:
        import capo_redshift.types.schedule_definition_list

        capo_redshift.types.schedule_definition_list._serialize_query(
            value["schedule_definitions"], pairs, f"{key_prefix}ScheduleDefinitions"
        )
    if "schedule_identifier" in value:
        pairs.append(
            (f"{key_prefix}ScheduleIdentifier", str(value["schedule_identifier"]))
        )
    if "schedule_description" in value:
        pairs.append(
            (f"{key_prefix}ScheduleDescription", str(value["schedule_description"]))
        )
    if "tags" in value:
        import capo_redshift.types.tag_list

        capo_redshift.types.tag_list._serialize_query(
            value["tags"], pairs, f"{key_prefix}Tags"
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "next_invocations" in value:
        pairs.append((f"{key_prefix}NextInvocations", str(value["next_invocations"])))
