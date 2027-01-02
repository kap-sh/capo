"""Generated from Smithy shape ``com.amazonaws.iam#ContextEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iam.types.context_key_name_type
    import capo_iam.types.context_key_type_enum
    import capo_iam.types.context_key_value_list_type


class ContextEntry(TypedDict, closed=True):
    context_key_name: NotRequired[
        "capo_iam.types.context_key_name_type.ContextKeyNameType"
    ]
    """<p>The full name of a condition context key, including the service prefix. For example, <code>aws:SourceIp</code> or <code>s3:VersionId</code>.</p>"""
    context_key_values: NotRequired[
        "capo_iam.types.context_key_value_list_type.ContextKeyValueListType"
    ]
    """<p>The value (or values, if the condition context key supports multiple values) to provide to the simulation when the key is referenced by a <code>Condition</code> element in an input policy.</p>"""
    context_key_type: NotRequired[
        "capo_iam.types.context_key_type_enum.ContextKeyTypeEnum"
    ]
    """<p>The data type of the value (or values) specified in the <code>ContextKeyValues</code> parameter.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ContextEntry, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "context_key_name" in value:
        pairs.append((f"{key_prefix}ContextKeyName", str(value["context_key_name"])))
    if "context_key_values" in value:
        import capo_iam.types.context_key_value_list_type

        capo_iam.types.context_key_value_list_type._serialize_query(
            value["context_key_values"], pairs, f"{key_prefix}ContextKeyValues"
        )
    if "context_key_type" in value:
        import capo_iam.types.context_key_type_enum

        capo_iam.types.context_key_type_enum._serialize_query(
            value["context_key_type"], pairs, f"{key_prefix}ContextKeyType"
        )
